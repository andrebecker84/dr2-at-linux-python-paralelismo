<p align="center">
<img src="docs/assets/abertura.svg" width="100%" alt="DR2-AT · Sistemas Operacionais com Linux e Python · do terminal ao kernel: processos, dispositivos, systemd e um Monte Carlo paralelo em container">
</p>

<p align="center">
<a href="https://andrebecker84.github.io/dr2-at-linux-python-paralelismo/"><img src="docs/assets/entrega.svg" width="100%" alt="Entregue: Assessment de Sistemas Operacionais com Linux e Python · 12 exercícios · 41 telas do terminal · 14 testes · página online · vídeo dispensado pelo professor"></a>
</p>

<p align="center">
<a href="https://andrebecker84.github.io/dr2-at-linux-python-paralelismo/"><img src="docs/assets/link-pagina.svg" width="49%" alt="Página online: o relatório completo, com as telas"></a>
<a href="docs/RELATORIO_AT.md"><img src="docs/assets/link-relatorio.svg" width="49%" alt="Relatório: 12 exercícios e 41 telas"></a>
<a href="src/monte_carlo_pi.py"><img src="docs/assets/link-programa.svg" width="49%" alt="Programa: src/monte_carlo_pi.py"></a>
<a href="Dockerfile"><img src="docs/assets/link-container.svg" width="49%" alt="Dockerfile: Monte Carlo em container"></a>
<a href="evidencias"><img src="docs/assets/link-evidencias.svg" width="49%" alt="Evidências: telas, textos, logs e medições"></a>
<a href="docs/context/rubrica-DR2-AT.md"><img src="docs/assets/link-rubrica.svg" width="49%" alt="Rubrica: critérios e onde são atendidos"></a>
</p>

<p align="center">
<img src="evidencias/graficos/ex12_escala.png" alt="Gráfico: tempo e speedup do Monte Carlo com 1 a 10 workers no host, no container e no container com o Python do host" width="100%">
<br/>
<sub>40 milhões de amostras, mediana de 5 rodadas. O container parece mais lento, mas a diferença é do Python da imagem: com o mesmo interpretador do host, as curvas se sobrepõem (Exercício 12).</sub>
</p>

---

<a id="indice"></a>

<picture><source media="(prefers-color-scheme: light)" srcset="docs/assets/secao-indice-light.svg"><img src="docs/assets/secao-indice.svg" width="100%" alt="≡ Índice"></picture>

| | O trabalho | | Qualidade e entrega |
|:---:|---|:---:|---|
| 01 | [Visão geral](#visao-geral) | 07 | [Testes automatizados](#testes) |
| 02 | [Os 12 exercícios](#exercicios) | 08 | [Atendimento à rubrica](#atendimento) |
| 03 | [Gráficos](#graficos) | 09 | [Estrutura do projeto](#estrutura) |
| 04 | [Arquitetura](#arquitetura) | 10 | [Estado do projeto](#estado) |
| 05 | [Stack](#stack) | 11 | [Referências](#referencias) |
| 06 | [Como executar](#como-executar) | 12 | [Licença](#licenca) |

---

<a id="visao-geral"></a>

<picture><source media="(prefers-color-scheme: light)" srcset="docs/assets/secao-visao-geral-light.svg"><img src="docs/assets/secao-visao-geral.svg" width="100%" alt="01 Visão geral"></picture>

São 12 exercícios, da linha de comando ao kernel, que terminam num programa paralelo em Python executado no host e num
container. Cada um tem teoria, comandos executados e análise.

<img src="docs/assets/competencias.svg" width="100%" alt="As quatro competências: linha de comando (Ex. 1 a 4 e 10), hardware e serviços (Ex. 5 a 8), containers (Ex. 9 e 12) e Python paralelo (Ex. 11 e 12)">

As telas são da execução real no meu terminal (WezTerm, Ubuntu do WSL2 e fish), sem recorte nem edição.

> **Bloco:** Ciência da Computação  
> **Disciplina:** Sistemas Operacionais com Linux e Python  
> **Trimestre:** 26E4_2  
> **Professor:** Leonardo Silva da Gloria  
> **Aluno:** André Luis Becker  
> **Sala:** GRLENGR2C2-N2-L1  
> **Modalidade:** Individual

> [!IMPORTANT]
> **Decisões declaradas**
> - **Vídeo de defesa:** dispensado pelo professor. O que ele demonstraria está no [relatório](docs/RELATORIO_AT.md#video).
> - **Ambiente:** WSL2, um kernel Linux real numa VM, com discos virtuais e o Docker em outra distribuição.
> - **Segurança:** nenhum disco real é alterado; o Exercício 6 particiona um disco em arquivo.
> - **Tempos:** medianas de 5 rodadas, comparadas só dentro da mesma tabela.

<p align="right"><a href="#indice">⬆ voltar ao índice</a></p>

---

<a id="exercicios"></a>

<picture><source media="(prefers-color-scheme: light)" srcset="docs/assets/secao-exercicios-light.svg"><img src="docs/assets/secao-exercicios.svg" width="100%" alt="02 Os 12 exercícios"></picture>

<p align="center">
<a href="docs/RELATORIO_AT.md#exercicio-1"><img src="docs/assets/ex01.svg" width="49%" alt="Exercício 1 · Estado do sistema: memória, disco, carga e processos críticos"></a>
<a href="docs/RELATORIO_AT.md#exercicio-2"><img src="docs/assets/ex02.svg" width="49%" alt="Exercício 2 · Arquivos do sistema: configuração, logs e binários lidos sem editar, com prova por hash"></a>
</p>

<p align="center">
<a href="docs/RELATORIO_AT.md#exercicio-3"><img src="docs/assets/ex03.svg" width="49%" alt="Exercício 3 · Pipelines: três processos num grupo só, pausados, retomados e encerrados juntos"></a>
<a href="docs/RELATORIO_AT.md#exercicio-4"><img src="docs/assets/ex04.svg" width="49%" alt="Exercício 4 · Kernel e escalonamento: CPU dividida na proporção dos pesos do nice"></a>
</p>

<p align="center">
<a href="docs/RELATORIO_AT.md#exercicio-5"><img src="docs/assets/ex05.svg" width="49%" alt="Exercício 5 · Dispositivos e sysfs: um teclado virtual aparece no sysfs e o logind o abre sozinho"></a>
<a href="docs/RELATORIO_AT.md#exercicio-6"><img src="docs/assets/ex06.svg" width="49%" alt="Exercício 6 · Partições e ext4: disco GPT em arquivo e uma gravação seguida do processo ao disco"></a>
</p>

<p align="center">
<a href="docs/RELATORIO_AT.md#exercicio-7"><img src="docs/assets/ex07.svg" width="49%" alt="Exercício 7 · systemd: o journald medido pelo cgroup e um serviço morto que volta sozinho"></a>
<a href="docs/RELATORIO_AT.md#exercicio-8"><img src="docs/assets/ex08.svg" width="49%" alt="Exercício 8 · Pacotes: simulação, instalação e a árvore de processos que o apt criou"></a>
</p>

<p align="center">
<a href="docs/RELATORIO_AT.md#exercicio-9"><img src="docs/assets/ex09.svg" width="49%" alt="Exercício 9 · Isolamento: um processo com três PIDs e o limite de CPU imposto pelo cgroup"></a>
<a href="docs/RELATORIO_AT.md#exercicio-10"><img src="docs/assets/ex10.svg" width="49%" alt="Exercício 10 · Sinais: STOP, CONT, USR1, HUP, TERM e KILL, cada um com o efeito medido"></a>
</p>

<p align="center">
<a href="docs/RELATORIO_AT.md#exercicio-11"><img src="docs/assets/ex11.svg" width="49%" alt="Exercício 11 · Monte Carlo paralelo: 12,77 s em série e 2,03 s com 10 workers"></a>
<a href="docs/RELATORIO_AT.md#exercicio-12"><img src="docs/assets/ex12.svg" width="49%" alt="Exercício 12 · Monte Carlo no Docker: o mesmo programa em container, com os workers vistos pelo host"></a>
</p>

<sub>Cada cartão abre o exercício no relatório. O [enunciado](docs/context/enunciado-DR2-AT.md) e a
[rubrica](docs/context/rubrica-DR2-AT.md) estão na íntegra em `docs/context/`.</sub>

<p align="right"><a href="#indice">⬆ voltar ao índice</a></p>

---

<a id="graficos"></a>

<picture><source media="(prefers-color-scheme: light)" srcset="docs/assets/secao-graficos-light.svg"><img src="docs/assets/secao-graficos.svg" width="100%" alt="03 Gráficos"></picture>

<p align="center">
<img src="evidencias/graficos/ex11_blocos.png" alt="Gráfico: tempo total e CPU do processo principal com 2, 10, 80, 1.000, 10.000 e 100.000 blocos" width="100%">
<br/>
<sub><b>Ex. 11</b> · por que chunking: com blocos pequenos demais, o processo principal gasta a CPU só distribuindo trabalho; com blocos de menos, sobram workers parados.</sub>
</p>

<p align="center">
<img src="evidencias/graficos/ex11_trabalho.png" alt="Gráfico: os 100 blocos distribuídos pelos 10 workers e as linhas de progresso do processo principal, no mesmo eixo de tempo" width="100%">
<br/>
<sub><b>Ex. 11</b> · o paralelismo visto pelo log: cada faixa é um bloco no worker que o calculou, e os losangos são o progresso gravado pelo laço asyncio durante o cálculo.</sub>
</p>

<p align="center">
<img src="evidencias/graficos/ex11_convergencia.png" alt="Gráfico: a estimativa parcial de π no log, dentro da faixa de dois desvios padrão, até 2,4 bilhões de amostras" width="49%">
<img src="evidencias/graficos/ex08_instalacao.png" alt="Gráfico: instante em que cada processo do apt apareceu, por etapa e usuário" width="49%">
<br/>
<sub><b>Ex. 11</b> · π parcial dentro da faixa de erro esperada. <b>Ex. 8</b> · os processos que uma instalação cria, por etapa.</sub>
</p>

<p align="center">
<img src="evidencias/graficos/ex11_coexistencia.png" alt="Gráfico: tempo e atraso do laço asyncio com cálculo, log e tarefas juntos, e o contraexemplo com o cálculo dentro do laço" width="100%">
<br/>
<sub><b>Ex. 11</b> · cálculo, log e asyncio convivem quase sem custo; o laço só trava se o cálculo rodar dentro dele.</sub>
</p>

<p align="center">
<img src="evidencias/graficos/ex12_memoria.png" alt="Gráfico: a soma do RSS dos processos, 281 MiB, e a memória do cgroup, 132 MiB" width="49%">
<img src="evidencias/graficos/ex12_limites.png" alt="Gráfico: speedup e atraso do laço com limite de CPU por cota e por conjunto" width="49%">
<br/>
<sub><b>Ex. 12</b> · a memória do container por duas medidas e o efeito de cada forma de limitar a CPU.</sub>
</p>

<p align="center">
<img src="evidencias/graficos/ex04_pesos.png" alt="Gráfico: CPU medida e prevista para quatro processos com pesos diferentes" width="100%">
<br/>
<sub><b>Ex. 4</b> · o kernel divide a CPU na proporção dos pesos do <code>nice</code>.</sub>
</p>

<p align="right"><a href="#indice">⬆ voltar ao índice</a></p>

---

<a id="arquitetura"></a>

<picture><source media="(prefers-color-scheme: light)" srcset="docs/assets/secao-arquitetura-light.svg"><img src="docs/assets/secao-arquitetura.svg" width="100%" alt="04 Arquitetura"></picture>

<p align="center">
<img src="docs/assets/diagramas/ex11_programa.svg" width="100%" alt="Diagrama do programa: o processo principal envia blocos por pipe aos workers do Pool, recebe os hits e mantém o laço asyncio; todos escrevem no mesmo log">
</p>

No container, o programa é o mesmo; mudam a entrada dos parâmetros, os PIDs e o destino do log:

<p align="center">
<img src="docs/assets/diagramas/ex12_container.svg" width="100%" alt="Diagrama do container: docker run, imagem, docker-init, mc-principal, forkserver, oito workers e o log gravado num volume do host">
</p>

| Parte | Onde | Papel |
|---|---|---|
| Cálculo | `contar_hits`, `executar_bloco` | a mesma função na versão serial e na paralela; uma semente por bloco |
| Planejamento | `planejar_blocos` | `samples = n_tasks × chunk_size`; combinação incoerente é recusada |
| Coordenação | `executar_paralelo` | entrega os blocos ao `Pool` e não calcula nada |
| Log | `anotar`, `registrar_progresso` | um `write()` por linha, em modo append, vindo de todos os processos |
| Monitores | `monitorar` | cada tarefa asyncio mede o próprio atraso, a prova de que o laço não bloqueia |
| Medições | `experimentos.py` | escala, tamanho do bloco e coexistência, com as configurações alternadas a cada rodada |

<p align="right"><a href="#indice">⬆ voltar ao índice</a></p>

---

<a id="stack"></a>

<picture><source media="(prefers-color-scheme: light)" srcset="docs/assets/secao-stack-light.svg"><img src="docs/assets/secao-stack.svg" width="100%" alt="05 Stack"></picture>

| Item | Uso |
|---|---|
| **Ubuntu 26.04 LTS (WSL2)** | Sistema dos exercícios, com kernel 6.18 e systemd como PID 1. |
| **Python 3.15** | Só a biblioteca padrão: `multiprocessing`, `asyncio`, `argparse`, `random`, `unittest`. Precisa do 3.13 ou superior, por causa do `os.process_cpu_count`. |
| **Docker** | Imagem `python:3.15-slim-trixie`, com usuário comum e log em volume. |
| **Ferramentas do sistema** | `ps`, `top`, `pidstat`, `lsof`, `fuser`, `udevadm`, `sfdisk`, `systemctl`, `journalctl`, `apt`, `dpkg`. |
| **WezTerm + fish** | Terminal das evidências; as telas não têm recorte nem edição. |

<p align="right"><a href="#indice">⬆ voltar ao índice</a></p>

---

<a id="como-executar"></a>

<picture><source media="(prefers-color-scheme: light)" srcset="docs/assets/secao-como-executar-light.svg"><img src="docs/assets/secao-como-executar.svg" width="100%" alt="06 Como executar"></picture>

### No host

```bash
cd src
python3 monte_carlo_pi.py --modo comparar --samples 100_000_000 --workers 10 --n-tasks 100
python3 monte_carlo_pi.py --modo paralelo --workers 4 --n-tasks 20 --chunk-size 500_000 --monitores 30
python3 experimentos.py blocos
```

| Parâmetro | Significado | Padrão |
|---|---|---|
| `--modo` | `serial`, `paralelo` ou `comparar` | `comparar` |
| `--samples` | total de pontos | 20.000.000 |
| `--workers` | processos do Pool | CPUs disponíveis |
| `--n-tasks` e `--chunk-size` | número de blocos e iterações por bloco | 8 blocos por worker |
| `--monitores` | tarefas asyncio (mínimo 20) | 20 |
| `--semente` | semente dos números aleatórios | 42 |
| `--log` | arquivo de log | `logs/monte_carlo.log` |
| `--json` | grava o resultado em JSON | não grava |

### No container

```bash
docker build -t dr2-at-montecarlo:1.0 .
mkdir -p logs
docker run --rm --init -v "$PWD/logs:/app/logs" dr2-at-montecarlo:1.0 --samples 40_000_000 --workers 8 --n-tasks 80
```

Os argumentos depois do nome da imagem vão para o programa, que no container inicia em modo paralelo.
Crie a pasta `logs` antes: se o Docker a criar, ela nasce com dono root, e o programa, que roda como
usuário comum, não consegue gravar.

> [!TIP]
> Com `--cpus 4`, informe também `--workers 4`. O Python não enxerga a cota e abriria um worker por
> CPU da máquina; com `--cpuset-cpus`, ele enxerga (Figura 12.6 do relatório).

### Scripts dos outros exercícios

```bash
bash src/ex10_tarefa_longa.sh                                                  # Ex. 10: tarefa que reage a sinais
sudo modprobe -a uinput evdev && sudo python3 src/ex05_teclado_virtual.py 60   # Ex. 5: teclado virtual por 60 s
```

O [`ex08_observar_filhos.sh`](src/ex08_observar_filhos.sh) é usado ao lado de uma instalação de pacote, como na Figura 8.2.

<p align="right"><a href="#indice">⬆ voltar ao índice</a></p>

---

<a id="testes"></a>

<picture><source media="(prefers-color-scheme: light)" srcset="docs/assets/secao-testes-light.svg"><img src="docs/assets/secao-testes.svg" width="100%" alt="07 Testes automatizados"></picture>

<img src="docs/assets/testes.svg" width="100%" alt="python3 -m unittest tests.test_monte_carlo_pi: 14 testes, todos ok">

```bash
cd src
python3 -m unittest tests.test_monte_carlo_pi
```

| Classe | Testes | O que confere |
|---|:---:|---|
| `TestNucleo` | 3 | estimativa dentro do erro esperado, reprodutibilidade e blocos independentes |
| `TestPlanejamento` | 4 | soma dos blocos, formas de configurar e recusa de valores inválidos |
| `TestParalelo` | 5 | resultado igual com qualquer número de workers, uso de vários processos, monitores e erros |
| `TestLog` | 1 | linhas inteiras, com data, PID e progresso |
| `TestSinais` | 1 | `SIGTERM` encerra o Pool e devolve 143 |

<p align="right"><a href="#indice">⬆ voltar ao índice</a></p>

---

<a id="atendimento"></a>

<picture><source media="(prefers-color-scheme: light)" srcset="docs/assets/secao-atendimento-light.svg"><img src="docs/assets/secao-atendimento.svg" width="100%" alt="08 Atendimento à rubrica"></picture>

| Competência da rubrica | Onde é atendida |
|---|---|
| 1. Linha de comando | Ex. 1 a 4, 6 e 11 |
| 2. Hardware e dispositivos | Ex. 5 a 8 |
| 3. Pacotes e containers | Ex. 9, 11 e 12 |
| 4. Python com paralelismo | Ex. 11 e 12; o vídeo foi dispensado pelo professor |

Os 20 critérios, cada um com a figura que o comprova, estão na [tabela do relatório](docs/RELATORIO_AT.md#rubrica).

<p align="right"><a href="#indice">⬆ voltar ao índice</a></p>

---

<a id="estrutura"></a>

<picture><source media="(prefers-color-scheme: light)" srcset="docs/assets/secao-estrutura-light.svg"><img src="docs/assets/secao-estrutura.svg" width="100%" alt="09 Estrutura do projeto"></picture>

```
linux_at/
├── Dockerfile                   imagem do Monte Carlo paralelo
├── LICENSE                      licença de código visível, com o aviso LGPD
├── src/
│   ├── monte_carlo_pi.py        Ex. 11 e 12: serial, paralelo, log contínuo e asyncio
│   ├── experimentos.py          medições de escala, tamanho do bloco e coexistência
│   ├── tests/                   14 testes
│   ├── ex05_teclado_virtual.py  teclado virtual pelo módulo uinput
│   ├── ex08_observar_filhos.sh  processos criados por uma instalação
│   └── ex10_tarefa_longa.sh     tarefa que trata HUP, USR1 e TERM
├── docs/
│   ├── RELATORIO_AT.md          teoria, telas e análise de cada exercício (base do PDF)
│   ├── index.html               página do trabalho, publicada pelo GitHub Pages
│   ├── assets/                  imagens do README e da página, diagramas e fontes (licença OFL)
│   └── context/                 enunciado e rubrica
└── evidencias/
    ├── telas/                   prints do WezTerm, NN-k = Exercício N, tela k
    ├── saidas/                  texto de cada tela
    ├── arquivos/                logs, JSON das medições e arquivos gerados nos exercícios
    └── graficos/                gráficos dos Exercícios 4, 8, 11 e 12
```

<p align="right"><a href="#indice">⬆ voltar ao índice</a></p>

---

<a id="estado"></a>

<picture><source media="(prefers-color-scheme: light)" srcset="docs/assets/secao-estado-light.svg"><img src="docs/assets/secao-estado.svg" width="100%" alt="10 Estado do projeto"></picture>

Os 12 exercícios estão documentados e os 14 testes passam. O PDF de entrega vai pela plataforma do Infnet e não é versionado
aqui. O professor Leonardo Silva da Gloria dispensou o vídeo de defesa.

<p align="right"><a href="#indice">⬆ voltar ao índice</a></p>

---

<a id="referencias"></a>

<picture><source media="(prefers-color-scheme: light)" srcset="docs/assets/secao-referencias-light.svg"><img src="docs/assets/secao-referencias.svg" width="100%" alt="11 Referências"></picture>

- DOCKER INC. *Docker documentation*: Dockerfile reference; Resource constraints; Volumes. 2026. Disponível em: <https://docs.docker.com/>. Acesso em: 15 dez. 2026.
- KERRISK, M. *The Linux programming interface*. San Francisco: No Starch Press, 2010.
- LOVE, R. *Linux kernel development*. 3. ed. Upper Saddle River: Addison-Wesley, 2010.
- PYTHON SOFTWARE FOUNDATION. *multiprocessing* e *asyncio*. 2026. Disponível em: <https://docs.python.org/3/>. Acesso em: 15 dez. 2026.
- STOICA, I.; ABDEL-WAHAB, H. *Earliest eligible virtual deadline first*. Norfolk: Old Dominion University, 1995.
- THE KERNEL DEVELOPMENT COMMUNITY. *The Linux kernel documentation*: EEVDF, cgroup v2, sysfs e uinput. 2026. Disponível em: <https://docs.kernel.org/>. Acesso em: 15 dez. 2026.
- WARD, B. *How Linux works*. 3. ed. San Francisco: No Starch Press, 2021.

<p align="right"><a href="#indice">⬆ voltar ao índice</a></p>

---

<a id="licenca"></a>

<picture><source media="(prefers-color-scheme: light)" srcset="docs/assets/secao-licenca-light.svg"><img src="docs/assets/secao-licenca.svg" width="100%" alt="12 Licença"></picture>

Copyright © 2026 André Luis Becker. Todos os direitos reservados, sobre a contribuição original
deste trabalho.

Este repositório é **de código visível (source-available), não de código aberto**. É público para
ser lido, estudado e avaliado, e o corpo docente da instituição avaliadora pode executá-lo
livremente para conferir a entrega. Qualquer outro uso, incluindo clonar, executar, modificar ou
redistribuir, depende de autorização escrita.

O enunciado e a rubrica não são alcançados por esta licença e seguem os termos de seus autores. As
fontes Poppins e JetBrains Mono, em `docs/assets/fonts/`, seguem a SIL Open Font License 1.1.

Os termos completos, com o anexo de proteção de dados (LGPD), estão na [LICENSE](LICENSE). Pedidos
de autorização são gratuitos: abra uma [issue](https://github.com/andrebecker84/dr2-at-linux-python-paralelismo/issues).

<p align="right"><a href="#indice">⬆ voltar ao índice</a></p>
