#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Experimentos de desempenho do Monte Carlo. Grava a mediana de várias rodadas em JSON.

    python3 experimentos.py escala        --saida resultados/escala_host.json
    python3 experimentos.py blocos        --saida resultados/blocos.json
    python3 experimentos.py coexistencia  --saida resultados/coexistencia.json

Cada rodada mede todas as configurações antes de começar a próxima. Assim, uma variação da máquina
(temperatura, outro programa) atinge todas, e não só a que estava sendo medida naquele momento.
"""
import argparse
import asyncio
import json
import os
import statistics
import tempfile
import time

from monte_carlo_pi import (ambiente, contar_hits, executar_paralelo, executar_serial, inteiro_positivo, monitorar,
                            planejar_blocos, resumir_atrasos)

SEMENTE = 42
CPUS = os.process_cpu_count()


def paralelo(samples, n_tasks, workers, **opcoes):
    return asyncio.run(executar_paralelo(planejar_blocos(samples, n_tasks), workers, SEMENTE, **opcoes))


async def calculo_dentro_do_laco(samples, n_monitores):
    """Contraexemplo: o cálculo roda na própria corrotina e o laço de eventos fica preso até ele acabar."""
    atrasos = []
    monitores = [asyncio.create_task(monitorar(i, atrasos)) for i in range(n_monitores)]
    await asyncio.sleep(0)
    inicio = time.perf_counter()
    contar_hits(samples, f'{SEMENTE}:laco')
    tempo = time.perf_counter() - inicio
    await asyncio.sleep(0.01)
    for m in monitores:
        m.cancel()
    return {'tempo': tempo, 'monitores': resumir_atrasos(n_monitores, atrasos)}


def configuracoes(experimento, log):
    """Devolve {nome do caso: função que roda uma medição}. O primeiro caso é a referência."""
    if experimento == 'escala':
        samples = 40_000_000
        casos = {'serial': lambda: executar_serial(samples, SEMENTE)}
        for w in (w for w in (1, 2, 4, 5, 6, 8, 10) if w <= CPUS):
            casos[f'{w} workers'] = lambda w=w: paralelo(samples, 80, w)
        return casos
    if experimento == 'blocos':
        samples = 20_000_000
        return {f'n_tasks {n}': lambda n=n: paralelo(samples, n, CPUS) for n in (80, 2, 10, 1_000, 10_000, 100_000)}
    samples, n = 100_000_000, 80
    return {'só o cálculo': lambda: paralelo(samples, n, CPUS),
            'cálculo + log': lambda: paralelo(samples, n, CPUS, caminho_log=log),
            'cálculo + 20 tarefas': lambda: paralelo(samples, n, CPUS, n_monitores=20),
            'cálculo + log + 20 tarefas': lambda: paralelo(samples, n, CPUS, caminho_log=log, n_monitores=20),
            'cálculo + log + 500 tarefas': lambda: paralelo(samples, n, CPUS, caminho_log=log, n_monitores=500),
            'cálculo dentro do laço': lambda: asyncio.run(calculo_dentro_do_laco(samples // CPUS, 20))}


def medir(casos, rodadas):
    medicoes = {nome: [] for nome in casos}
    for rodada in range(1, rodadas + 1):
        for nome, rodar in casos.items():
            medicoes[nome].append(rodar())
        print(f'\r  rodada {rodada}/{rodadas} concluída', end='', flush=True)
    print()
    return medicoes


def resumir(medicoes):
    linhas = []
    for nome, lista in medicoes.items():
        tempos = [m['tempo'] for m in lista]
        linha = {'caso': nome, 'tempo': statistics.median(tempos), 'min': min(tempos), 'max': max(tempos)}
        if 'cpu_principal' in lista[0]:
            linha['cpu_principal'] = statistics.median(m['cpu_principal'] for m in lista)
        monitores = [m['monitores'] for m in lista if m.get('monitores', {}).get('ciclos')]
        if monitores:
            for chave in ('atraso_mediano_ms', 'atraso_p99_ms'):
                linha[chave] = statistics.median(m[chave] for m in monitores)
        linhas.append(linha)
    for linha in linhas:
        linha['razao'] = linhas[0]['tempo'] / linha['tempo']
    return linhas


def mostrar(linhas):
    print(f'\n  {"caso":<29}{"mediana (s)":>12}{"mín":>8}{"máx":>8}{"1º caso ÷ caso":>16}{"CPU principal (s)":>19}'
          f'{"atraso med / p99 (ms)":>23}')
    for l in linhas:
        cpu = f'{l["cpu_principal"]:.3f}' if 'cpu_principal' in l else '-'
        atraso = f'{l["atraso_mediano_ms"]:.2f} / {l["atraso_p99_ms"]:.2f}' if 'atraso_p99_ms' in l else '-'
        print(f'  {l["caso"]:<29}{l["tempo"]:>12.3f}{l["min"]:>8.3f}{l["max"]:>8.3f}{l["razao"]:>15.2f}x'
              f'{cpu:>19}{atraso:>23}')


def main():
    p = argparse.ArgumentParser(description='Experimentos de desempenho do Monte Carlo.')
    p.add_argument('experimento', choices=('escala', 'blocos', 'coexistencia'))
    p.add_argument('--rodadas', type=inteiro_positivo, default=5)
    p.add_argument('--saida')
    args = p.parse_args()
    print(f'Experimento {args.experimento} | {ambiente()} | mediana de {args.rodadas} rodadas')
    with tempfile.TemporaryDirectory() as pasta:
        linhas = resumir(medir(configuracoes(args.experimento, os.path.join(pasta, 'exp.log')), args.rodadas))
    mostrar(linhas)
    if args.saida:
        os.makedirs(os.path.dirname(args.saida) or '.', exist_ok=True)
        with open(args.saida, 'w', encoding='utf-8') as f:
            json.dump({'ambiente': ambiente(), 'rodadas': args.rodadas, 'linhas': linhas}, f, ensure_ascii=False,
                      indent=2)


if __name__ == '__main__':
    main()
