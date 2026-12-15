#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Aproximação de π por Monte Carlo: versão serial e versão paralela com multiprocessing.Pool.

    python3 monte_carlo_pi.py --modo comparar --samples 40000000 --workers 8 --n-tasks 80
    python3 monte_carlo_pi.py --modo paralelo --n-tasks 100 --chunk-size 250000

Sorteia pontos (x, y) uniformes em (-1, 1), conta os que caem no círculo (x² + y² <= 1) e estima
π = 4 · hits / total. Durante a versão paralela, três atividades convivem:

  1. cálculo       os workers do Pool, um processo por CPU, cada um com um bloco de cada vez;
  2. E/S contínua  um arquivo de log, com linhas do processo principal e dos workers (data, PID, progresso);
  3. asyncio       20 ou mais rotinas de monitoramento no laço de eventos do processo principal.

O processo principal não calcula nada: só coordena. Por isso o laço de eventos fica livre.
"""
import argparse
import asyncio
import json
import math
import multiprocessing as mp
import os
import platform
import random
import signal
import sys
import time
from datetime import datetime

MIN_MONITORES = 20
INTERVALO_LOG = 0.25
ROTINAS = ('cpu', 'memoria', 'disco', 'progresso')


# ---------------------------------------------------------------- núcleo: puro, sem E/S
def contar_hits(samples_partial, semente):
    """Sorteia samples_partial pontos e devolve quantos caíram dentro do círculo."""
    sorteia = random.Random(semente).random
    hits = 0
    for _ in range(samples_partial):
        x = 2.0 * sorteia() - 1.0
        y = 2.0 * sorteia() - 1.0
        if x * x + y * y <= 1.0:
            hits += 1
    return hits


def estimar_pi(hits, total):
    return 4.0 * hits / total


def erro_padrao(total):
    """Desvio padrão da estimativa: 4·√(p(1-p)/n), com p = π/4. Cai com √n."""
    p = math.pi / 4
    return 4.0 * math.sqrt(p * (1 - p) / total)


def planejar_blocos(samples=None, n_tasks=None, chunk_size=None):
    """Divide o trabalho em blocos. Bastam dois dos três parâmetros: samples = n_tasks · chunk_size."""
    if samples is None:
        if n_tasks is None or chunk_size is None:
            raise ValueError('informe --samples, ou --n-tasks junto com --chunk-size')
        return [chunk_size] * n_tasks
    if n_tasks is not None and chunk_size is not None and n_tasks * chunk_size != samples:
        raise ValueError(f'n_tasks · chunk_size = {n_tasks * chunk_size}, mas samples = {samples}: '
                         'informe só dois dos três')
    if n_tasks is None:
        n_tasks = math.ceil(samples / chunk_size)
    if n_tasks > samples:
        raise ValueError(f'n_tasks ({n_tasks}) maior que samples ({samples}): haveria blocos vazios')
    base, sobra = divmod(samples, n_tasks)
    return [base + 1] * sobra + [base] * (n_tasks - sobra)


# ---------------------------------------------------------------- log: uma linha por write(), em modo append
def anotar(caminho, papel, mensagem):
    """Acrescenta uma linha ao log, com a data (e o fuso) e o PID de quem escreve.

    O_APPEND e um único write(): as linhas do processo principal e dos workers não se misturam.
    """
    if not caminho:
        return
    agora = datetime.now().astimezone().isoformat(sep=' ', timespec='milliseconds')
    linha = f'{agora} | pid={os.getpid():<7} | {papel:<9} | {mensagem}\n'
    descritor = os.open(caminho, os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o644)
    try:
        os.write(descritor, linha.encode())
    finally:
        os.close(descritor)


# ---------------------------------------------------------------- workers
def nomear_processo(nome):
    """Troca o nome que ps e top mostram na coluna COMMAND (até 15 caracteres). Só existe no Linux."""
    try:
        with open('/proc/self/comm', 'w') as f:
            f.write(nome)
    except OSError:
        pass


def preparar_worker(caminho_log):
    """Roda uma vez em cada worker. O Ctrl+C fica com o processo principal, que encerra o Pool."""
    signal.signal(signal.SIGINT, signal.SIG_IGN)
    nomear_processo('mc-worker')
    anotar(caminho_log, 'worker', f'worker pronto (ppid={os.getppid()})')


def executar_bloco(indice, samples_partial, semente, caminho_log):
    """Uma tarefa do Pool. Cada bloco tem a própria semente: o resultado não depende de qual worker o pega."""
    inicio = time.perf_counter()
    hits = contar_hits(samples_partial, f'{semente}:{indice}')
    anotar(caminho_log, 'worker', f'bloco {indice + 1} concluído: {samples_partial} iterações, {hits} hits, '
                                  f'{time.perf_counter() - inicio:.3f} s')
    return hits, samples_partial, os.getpid()


# ---------------------------------------------------------------- estado da simulação
class Progresso:
    """Soma parcial dos blocos.

    Só a thread de resultados do Pool chama somar() e falhar(). A soma é trocada de uma vez, como tupla: quem lê no
    laço de eventos vê sempre hits e amostras do mesmo instante, sem trava. O laço só é acordado no fim.
    """

    def __init__(self, blocos):
        self.total, self.n_blocos = sum(blocos), len(blocos)
        self.parcial = (0, 0, 0)            # hits, amostras, blocos
        self.blocos_por_worker = {}
        self.laco = asyncio.get_running_loop()
        self.fim = self.laco.create_future()

    def somar(self, resultado):
        hits, samples, pid = resultado
        self.parcial = (self.parcial[0] + hits, self.parcial[1] + samples, self.parcial[2] + 1)
        self.blocos_por_worker[pid] = self.blocos_por_worker.get(pid, 0) + 1
        if self.parcial[2] == self.n_blocos:
            self.laco.call_soon_threadsafe(self._encerrar, None)

    def falhar(self, erro):
        self.laco.call_soon_threadsafe(self._encerrar, erro)

    def _encerrar(self, erro):
        if self.fim.done():
            return
        if erro:
            self.fim.set_exception(erro)
        else:
            self.fim.set_result(None)

    def __str__(self):
        hits, feitos, blocos = self.parcial
        pi = f'{estimar_pi(hits, feitos):.6f}' if feitos else '-'
        return f'progresso {100 * feitos / self.total:5.1f}% | blocos {blocos}/{self.n_blocos} | pi parcial {pi}'


# ---------------------------------------------------------------- tarefas assíncronas do processo principal
async def registrar_progresso(progresso, caminho_log, barra):
    while True:
        anotar(caminho_log, 'principal', progresso)
        if barra:
            print(f'\r  {progresso}', end='', flush=True)
        await asyncio.sleep(INTERVALO_LOG)


async def monitorar(indice, atrasos):
    """Rotina de monitoramento simulada. Mede o próprio atraso: quanto o laço demorou além do sleep pedido."""
    intervalo = 0.05 + 0.01 * indice
    while True:
        inicio = time.perf_counter()
        await asyncio.sleep(intervalo)
        atrasos.append((ROTINAS[indice % len(ROTINAS)], time.perf_counter() - inicio - intervalo))


def resumir_atrasos(n_monitores, atrasos):
    valores = sorted(a for _, a in atrasos)
    if not valores:
        return {'tarefas': n_monitores, 'ciclos': 0}
    return {'tarefas': n_monitores, 'ciclos': len(valores), 'atraso_mediano_ms': 1000 * valores[len(valores) // 2],
            'atraso_p99_ms': 1000 * valores[int(len(valores) * 0.99)], 'atraso_max_ms': 1000 * valores[-1]}


# ---------------------------------------------------------------- as duas versões
def executar_serial(samples, semente):
    """Um único processo e um único laço, sem Pool, sem threads e sem asyncio."""
    inicio = time.perf_counter()
    hits = contar_hits(samples, f'{semente}:serial')
    return {'versao': 'serial', 'pi': estimar_pi(hits, samples), 'hits': hits, 'samples': samples,
            'tempo': time.perf_counter() - inicio}


async def executar_paralelo(blocos, workers, semente, caminho_log=None, n_monitores=0, barra=False):
    """Pool de processos para o cálculo e laço de eventos para o log e os monitores."""
    inicio, cpu = time.perf_counter(), time.process_time()
    progresso, atrasos = Progresso(blocos), []
    auxiliares = [asyncio.create_task(monitorar(i, atrasos)) for i in range(n_monitores)]
    if caminho_log or barra:
        auxiliares.append(asyncio.create_task(registrar_progresso(progresso, caminho_log, barra)))
    anotar(caminho_log, 'principal', f'início: {progresso.total} amostras, {len(blocos)} blocos de até {max(blocos)}, '
                                     f'{workers} workers, {n_monitores} monitores')
    try:
        with mp.Pool(workers, preparar_worker, (caminho_log,)) as pool:
            for i, samples_partial in enumerate(blocos):
                pool.apply_async(executar_bloco, (i, samples_partial, semente, caminho_log),
                                 callback=progresso.somar, error_callback=progresso.falhar)
            await progresso.fim
            pool.close()
            pool.join()
    except asyncio.CancelledError:
        anotar(caminho_log, 'principal', f'interrompido por sinal | {progresso}')
        raise
    finally:
        for tarefa in auxiliares:
            tarefa.cancel()
        await asyncio.gather(*auxiliares, return_exceptions=True)
    hits, samples, _ = progresso.parcial
    resultado = {'versao': 'paralela', 'pi': estimar_pi(hits, samples), 'hits': hits, 'samples': samples,
                 'tempo': time.perf_counter() - inicio, 'cpu_principal': time.process_time() - cpu,
                 'n_workers': workers, 'blocos_por_worker': progresso.blocos_por_worker,
                 'monitores': resumir_atrasos(n_monitores, atrasos)}
    anotar(caminho_log, 'principal', progresso)
    anotar(caminho_log, 'principal', f'fim: pi = {resultado["pi"]:.8f} em {resultado["tempo"]:.3f} s')
    if barra:
        print(f'\r  {progresso}')
    return resultado


async def com_encerramento_limpo(corrotina):
    """SIGTERM e SIGINT cancelam a simulação. Sem isso, como PID 1 de um container, o programa ignoraria o SIGTERM."""
    tarefa, recebido = asyncio.ensure_future(corrotina), []

    def parar(sinal):
        recebido.append(sinal)
        tarefa.cancel()

    for sinal in (signal.SIGTERM, signal.SIGINT):
        asyncio.get_running_loop().add_signal_handler(sinal, parar, sinal)
    try:
        return await tarefa
    except asyncio.CancelledError:
        sinal = recebido[0] if recebido else signal.SIGINT
        print(f'\n  interrompido por {sinal.name}: Pool encerrado e log fechado')
        sys.exit(128 + sinal)


# ---------------------------------------------------------------- linha de comando
def inteiro_positivo(texto):
    valor = int(texto.replace('_', ''))
    if valor < 1:
        raise argparse.ArgumentTypeError(f'{texto}: precisa ser um inteiro maior que zero')
    return valor


def monitores_validos(texto):
    valor = inteiro_positivo(texto)
    if valor < MIN_MONITORES:
        raise argparse.ArgumentTypeError(f'{texto}: use no mínimo {MIN_MONITORES} tarefas assíncronas')
    return valor


def ler_argumentos(argv=None):
    p = argparse.ArgumentParser(description='Aproximação de π por Monte Carlo, serial e paralela.')
    p.add_argument('--modo', choices=('serial', 'paralelo', 'comparar'), default='comparar')
    p.add_argument('--samples', type=inteiro_positivo, help='total de pontos (padrão: 20.000.000)')
    p.add_argument('--workers', type=inteiro_positivo, default=os.process_cpu_count(), help='processos do Pool')
    p.add_argument('--n-tasks', type=inteiro_positivo, help='número de blocos (padrão: 8 por worker)')
    p.add_argument('--chunk-size', type=inteiro_positivo, help='iterações de cada bloco (samples_partial)')
    p.add_argument('--monitores', type=monitores_validos, default=MIN_MONITORES, help='tarefas asyncio (mínimo 20)')
    p.add_argument('--semente', type=int, default=42)
    p.add_argument('--log', default=os.path.join('logs', 'monte_carlo.log'), help='arquivo de log')
    p.add_argument('--json', metavar='ARQUIVO', help='grava os resultados em JSON')
    args = p.parse_args(argv)
    if args.samples is None and (args.n_tasks is None or args.chunk_size is None):
        args.samples = 20_000_000
    if args.n_tasks is None and args.chunk_size is None:
        args.n_tasks = min(8 * args.workers, args.samples)
    try:
        args.blocos = planejar_blocos(args.samples, args.n_tasks, args.chunk_size)
    except ValueError as erro:
        p.error(str(erro))
    return args


# ---------------------------------------------------------------- relatório no terminal
def numero(valor):
    return f'{valor:,}'.replace(',', '.')


def ambiente():
    onde = 'container' if os.path.exists('/.dockerenv') else 'host'
    return (f'{onde} {platform.node()} | Python {platform.python_version()} ({platform.python_compiler().split()[0]}) | '
            f'kernel {platform.release()} | {os.process_cpu_count()} CPUs')


def mostrar_plano(args):
    blocos, paralelo = args.blocos, args.modo != 'serial'
    print(f'Monte Carlo para π | {ambiente()}')
    print(f'  processo principal PID {os.getpid()} | amostras {numero(sum(blocos))} | semente {args.semente}')
    if paralelo:
        print(f'  {args.workers} workers ({mp.get_start_method()}) | n_tasks {numero(len(blocos))} | '
              f'chunk_size {numero(max(blocos))} | {args.monitores} tarefas asyncio | log {args.log}')


def mostrar_resultados(resultados):
    print(f'\n  {"versão":<10}{"π estimado":>13}{"erro":>12}{"erro/σ":>9}{"tempo (s)":>12}{"milhões/s":>12}')
    for r in resultados:
        erro = r['pi'] - math.pi
        print(f'  {r["versao"]:<10}{r["pi"]:>13.8f}{erro:>+12.2e}{abs(erro) / erro_padrao(r["samples"]):>9.2f}'
              f'{r["tempo"]:>12.3f}{r["samples"] / r["tempo"] / 1e6:>12.1f}')
    paralela = resultados[-1]
    if len(resultados) == 2:
        speedup, n = resultados[0]['tempo'] / paralela['tempo'], paralela['n_workers']
        print(f'\n  speedup {speedup:.2f}x com {n} workers | eficiência {100 * speedup / n:.0f}% | '
              f'diferença entre as estimativas {abs(resultados[0]["pi"] - paralela["pi"]):.2e}')
    if paralela['versao'] == 'paralela':
        divisao = ' '.join(f'{pid}:{n}' for pid, n in sorted(paralela['blocos_por_worker'].items()))
        m = paralela['monitores']
        atraso = (f'mediana {m["atraso_mediano_ms"]:.2f} ms, p99 {m["atraso_p99_ms"]:.2f} ms, '
                  f'máximo {m["atraso_max_ms"]:.2f} ms' if m['ciclos'] else 'sem ciclos completos')
        print(f'  blocos por worker (PID:blocos)  {divisao}')
        print(f'  asyncio: {m["tarefas"]} tarefas, {m["ciclos"]} ciclos | atraso do laço: {atraso}')


def main(argv=None):
    args = ler_argumentos(argv)
    nomear_processo('mc-principal')
    if os.path.dirname(args.log):
        os.makedirs(os.path.dirname(args.log), exist_ok=True)
    mostrar_plano(args)
    resultados = []
    if args.modo in ('serial', 'comparar'):
        resultados.append(executar_serial(sum(args.blocos), args.semente))
    if args.modo in ('paralelo', 'comparar'):
        resultados.append(asyncio.run(com_encerramento_limpo(executar_paralelo(
            args.blocos, args.workers, args.semente, args.log, args.monitores, barra=sys.stdout.isatty()))))
    mostrar_resultados(resultados)
    if args.json:
        with open(args.json, 'w', encoding='utf-8') as f:
            json.dump({'ambiente': ambiente(), 'resultados': resultados}, f, ensure_ascii=False, indent=2)


if __name__ == '__main__':
    main()
