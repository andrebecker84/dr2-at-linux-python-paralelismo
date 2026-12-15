# -*- coding: utf-8 -*-
"""Testes do Monte Carlo. Dentro de src/: python3 -m unittest -v tests.test_monte_carlo_pi"""
import asyncio
import contextlib
import io
import math
import os
import re
import signal
import subprocess
import sys
import tempfile
import time
import unittest

import monte_carlo_pi as mc

PROGRAMA = os.path.abspath(mc.__file__)


def rodar(blocos, workers=2, **opcoes):
    return asyncio.run(mc.executar_paralelo(blocos, workers, 42, **opcoes))


def ler(caminho):
    with open(caminho, encoding='utf-8') as f:
        return f.read()


class TestNucleo(unittest.TestCase):
    def test_estimativa_fica_dentro_do_erro_esperado(self):
        n = 400_000
        self.assertLess(abs(mc.estimar_pi(mc.contar_hits(n, 'x'), n) - math.pi), 5 * mc.erro_padrao(n))

    def test_mesma_semente_mesmo_resultado(self):
        self.assertEqual(mc.contar_hits(50_000, '42:0'), mc.contar_hits(50_000, '42:0'))

    def test_blocos_diferentes_sorteiam_pontos_diferentes(self):
        self.assertNotEqual(mc.contar_hits(50_000, '42:0'), mc.contar_hits(50_000, '42:1'))


class TestPlanejamento(unittest.TestCase):
    def test_soma_dos_blocos_e_o_total_mesmo_com_resto(self):
        blocos = mc.planejar_blocos(samples=1_000_003, n_tasks=7)
        self.assertEqual((sum(blocos), len(blocos), max(blocos) - min(blocos)), (1_000_003, 7, 1))

    def test_tres_formas_de_configurar(self):
        self.assertEqual(mc.planejar_blocos(n_tasks=4, chunk_size=250), [250] * 4)
        self.assertEqual(mc.planejar_blocos(samples=1000, chunk_size=250), [250] * 4)
        self.assertEqual(mc.planejar_blocos(samples=1000, n_tasks=4), [250] * 4)

    def test_configuracao_incoerente_e_recusada(self):
        for opcoes in ({'samples': 10, 'n_tasks': 3, 'chunk_size': 9}, {'samples': 2, 'n_tasks': 5}, {'n_tasks': 5}):
            with self.subTest(opcoes), self.assertRaises(ValueError):
                mc.planejar_blocos(**opcoes)

    def test_linha_de_comando_recusa_valores_invalidos(self):
        for argv in (['--monitores', '19'], ['--samples', '0'], ['--workers', '-1']):
            with self.subTest(argv), contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
                mc.ler_argumentos(argv)


class TestParalelo(unittest.TestCase):
    def test_resultado_nao_depende_do_numero_de_workers(self):
        blocos = [20_000] * 8
        esperado = sum(mc.contar_hits(n, f'42:{i}') for i, n in enumerate(blocos))
        self.assertEqual({rodar(blocos, w)['hits'] for w in (1, 2, 4)}, {esperado})

    def test_usa_mais_de_um_processo_e_nenhum_e_o_principal(self):
        pids = rodar([300_000] * 12, 3)['blocos_por_worker']
        self.assertGreater(len(pids), 1)
        self.assertNotIn(os.getpid(), pids)

    def test_monitores_nao_esperam_o_calculo(self):
        resultado = rodar([2_000_000] * 4, 2, n_monitores=20)
        self.assertGreaterEqual(resultado['monitores']['ciclos'], 20)
        self.assertLess(resultado['monitores']['atraso_mediano_ms'], 50)

    def test_erro_num_worker_chega_ao_processo_principal(self):
        with self.assertRaises(TypeError):
            rodar([10, 10.5])

    def test_relatorio_sem_nenhum_ciclo_de_monitor(self):
        resultado = rodar([10], 1) | {'monitores': mc.resumir_atrasos(20, [])}
        with contextlib.redirect_stdout(io.StringIO()) as saida:
            mc.mostrar_resultados([resultado])
        self.assertIn('sem ciclos completos', saida.getvalue())


class TestLog(unittest.TestCase):
    LINHA = re.compile(r'\d{4}-\d\d-\d\d \d\d:\d\d:\d\d\.\d{3}[+-]\d\d:\d\d \| pid=\d+ +\| (principal|worker) +\| .+')

    def test_linhas_inteiras_com_data_pid_e_progresso(self):
        with tempfile.TemporaryDirectory() as pasta:
            log = os.path.join(pasta, 'mc.log')
            rodar([50_000] * 40, 4, caminho_log=log)
            linhas = ler(log).splitlines()
        self.assertTrue(all(self.LINHA.fullmatch(l) for l in linhas))
        self.assertEqual(sum('concluído' in l for l in linhas), 40)
        self.assertIn('progresso 100.0%', linhas[-2])
        self.assertGreater(len({re.search(r'pid=(\d+)', l).group(1) for l in linhas}), 1)


class TestSinais(unittest.TestCase):
    def test_sigterm_encerra_o_pool_e_devolve_143(self):
        with tempfile.TemporaryDirectory() as pasta:
            log = os.path.join(pasta, 'mc.log')
            p = subprocess.Popen([sys.executable, PROGRAMA, '--modo', 'paralelo', '--samples', '2_000_000_000',
                                  '--workers', '2', '--log', log], stdout=subprocess.DEVNULL)
            limite = time.time() + 20
            while time.time() < limite and not (os.path.exists(log) and 'worker pronto' in ler(log)):
                time.sleep(0.1)
            p.send_signal(signal.SIGTERM)
            self.assertEqual(p.wait(timeout=20), 143)
            self.assertIn('interrompido por sinal', ler(log))


if __name__ == '__main__':
    unittest.main()
