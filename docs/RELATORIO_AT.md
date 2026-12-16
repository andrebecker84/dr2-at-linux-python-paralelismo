<!-- so-github -->
<p align="center">
<img src="assets/relatorio.svg" width="100%" alt="Relatório do DR2-AT: teoria, comandos executados no terminal e análise de cada um dos 12 exercícios">
</p>

<p align="center">
<a href="context/enunciado-DR2-AT.md"><img src="assets/link-enunciado.svg" width="49%" alt="Enunciado na íntegra"></a>
<a href="context/rubrica-DR2-AT.md"><img src="assets/link-rubrica.svg" width="49%" alt="Rubrica: critérios e onde são atendidos"></a>
<a href="../src/monte_carlo_pi.py"><img src="assets/link-programa.svg" width="49%" alt="Programa: src/monte_carlo_pi.py"></a>
<a href="../evidencias"><img src="assets/link-evidencias.svg" width="49%" alt="Evidências: telas, textos, logs e medições"></a>
<a href="https://andrebecker84.github.io/dr2-at-linux-python-paralelismo/"><img src="assets/link-pagina.svg" width="49%" alt="Página online: este relatório com as telas"></a>
<a href="../README.md"><img src="assets/link-readme.svg" width="49%" alt="README: visão geral do projeto"></a>
</p>
<!-- /so-github -->

| | |
|---|---|
| **Bloco** | Ciência da Computação · DR2-AT |
| **Disciplina** | Sistemas Operacionais com Linux e Python |
| **Trimestre** | 26E4_2 |
| **Professor** | Leonardo Silva da Gloria |
| **Aluno** | André Luis Becker |
| **Sala** | GRLENGR2C2-N2-L1 |
| **Repositório** | [andrebecker84/dr2-at-linux-python-paralelismo](https://github.com/andrebecker84/dr2-at-linux-python-paralelismo) |
| **Página** | [andrebecker84.github.io/dr2-at-linux-python-paralelismo](https://andrebecker84.github.io/dr2-at-linux-python-paralelismo/) |

<!--
Base do documento de entrega em PDF. Os blocos "codigo" reproduzem trechos de src/; o que fica entre
"so-github" e as âncoras <a id> aparece só aqui, no GitHub.
-->

<!-- so-github -->
<a id="sumario"></a>

## Sumário

| | Seção | | Seção |
|:-:|---|:-:|---|
| | [Apresentação](#apresentacao) · [Rubrica](#rubrica) | 7 | [Inicialização e systemd](#exercicio-7) |
| 1 | [Inspeção inicial do sistema](#exercicio-1) | 8 | [Gerenciamento de pacotes](#exercicio-8) |
| 2 | [Navegação e inspeção de arquivos](#exercicio-2) | 9 | [Containers e isolamento](#exercicio-9) |
| 3 | [Pipelines e controle de processos](#exercicio-3) | 10 | [Processos e sinais](#exercicio-10) |
| 4 | [Kernel, abstrações e escalonamento](#exercicio-4) | 11 | [Paralelismo em Python](#exercicio-11) |
| 5 | [Dispositivos e sysfs](#exercicio-5) | 12 | [Monte Carlo em container](#exercicio-12) |
| 6 | [Partições e sistemas de arquivos](#exercicio-6) | | [Vídeo](#video) · [Referências](#referencias) |

---
<!-- /so-github -->

<a id="apresentacao"></a>

## Apresentação

Executei os 12 exercícios no Ubuntu 26.04.1 LTS, no WSL2 do Windows 11, e cada um traz a teoria, os
comandos executados e a minha resposta. As telas foram capturadas direto da janela do meu terminal (WezTerm, com
o shell fish), sem recorte nem edição. Nos exercícios que pedem monitoramento em paralelo, a janela está dividida: um painel
executa e o outro observa no mesmo instante. A Figura N.k é a k-ésima tela do Exercício N.
Quando a saída é mais longa que a janela, o começo rola para fora da imagem; o texto completo de cada tela está em
`evidencias/saidas/`, no repositório. Os diagramas e os gráficos são meus e usam só números dessas telas, dos logs e dos arquivos de
medição.

| Ex. | Tema | Resultado principal |
|---|---|---|
| 1 | Estado do sistema | máquina ociosa, 13 GiB de memória disponível, 1% do disco em uso; processos críticos identificados |
| 2 | Arquivos do sistema | leitura sem edição, comprovada por `sha256sum`; `lsof` mostra quem escreve e quem lê o log |
| 3 | Pipelines | três processos num só grupo, pausados, retomados e encerrados juntos |
| 4 | Kernel e escalonamento | a CPU dividida em 69,5 / 22,7 / 7,4%, a proporção exata dos pesos do `nice` |
| 5 | sysfs | um teclado virtual aparece no sysfs, e o `systemd-logind` é o primeiro a abri-lo |
| 6 | Partições | disco GPT montado do zero; gravação síncrona vista do processo até o disco |
| 7 | systemd | `systemd-journald` medido pelo cgroup; serviço morto com `SIGKILL` volta sozinho |
| 8 | Pacotes | simulação, instalação real e a árvore de processos que o `apt-get` criou |
| 9 | Containers | um processo com três PIDs ao mesmo tempo; limite de CPU imposto pelo cgroup |
| 10 | Sinais | `STOP`, `CONT`, `USR1`, `HUP`, `TERM` e `KILL`, cada um com o efeito medido |
| 11 | Monte Carlo paralelo | 12,773 s em série e 2,027 s com 10 workers: 6,30 vezes mais rápido |
| 12 | Monte Carlo em container | mesmas estimativas do host; 4,92 vezes mais rápido com 10 workers; o isolamento em si quase não custa tempo |

O código, as telas e os arquivos de evidência estão no repositório público, e este relatório também pode ser lido como página:

https://github.com/andrebecker84/dr2-at-linux-python-paralelismo

https://andrebecker84.github.io/dr2-at-linux-python-paralelismo/

Decisões que valem para o trabalho todo:

- **Root só onde é preciso.** A maior parte roda com o usuário comum `becker`. Carregar módulo do kernel, particionar e instalar pacote exigem root; nesses casos abri um painel com `wsl -u root`, o equivalente a um `sudo -i`. O prompt mostra quem executou: `becker@` ou `root@`.
- **O WSL2 explica vários resultados.** Ele roda um kernel Linux real numa VM do Hyper-V, com systemd como PID 1. Os discos são virtuais, não há teclado dentro da VM (Ex. 5), os discos do sistema não têm tabela de partições (Ex. 6) e o Docker Desktop roda os containers em outra distribuição da mesma VM (Ex. 9 e 12). Mostro cada caso com evidência.
- **Os discos reais não são tocados.** O Ex. 6 particiona um disco em arquivo, criado e apagado ali mesmo.
- **Tempos variam; contagens, não.** As medições são medianas de 5 rodadas. Ainda assim, o mesmo cálculo em série levou perto do dobro do tempo em algumas sessões (detalhe no Ex. 11), então só comparo tempos medidos em sequência.

<a id="rubrica"></a>

## Onde cada critério da rubrica é atendido

| Competência | Critério | Evidência |
|---|---|---|
| 1. Linha de comando | data, uptime, memória e disco | Ex. 1 (Figura 1.1) |
| 1. Linha de comando | processos com PID, usuário, CPU e memória | Ex. 1 (1.2 e 1.3), Ex. 4 (4.2), Ex. 11 (11.2) |
| 1. Linha de comando | navegar até configuração, logs e binários | Ex. 2 (2.1 e 2.2) |
| 1. Linha de comando | manipular arquivos preservando a integridade | Ex. 2 (`sha256sum`), Ex. 3, Ex. 6 (disco em arquivo) |
| 1. Linha de comando | camadas entre usuário, kernel e hardware | Ex. 4 (Diagrama 2, texto e 4.1) |
| 2. Hardware e dispositivos | investigar dispositivos pelo sysfs | Ex. 5 (5.1, 5.2 e Diagrama 3) |
| 2. Hardware e dispositivos | armazenamento, partições e sistemas de arquivos | Ex. 6 (6.1, 6.2 e Diagrama 4) |
| 2. Hardware e dispositivos | correlacionar dispositivos e processos | Ex. 5 (5.3), Ex. 6 (6.3) |
| 2. Hardware e dispositivos | gerenciador de pacotes | Ex. 8 (8.1 a 8.3 e Gráfico 2) |
| 2. Hardware e dispositivos | estado de serviços do systemd | Ex. 7 (7.1 a 7.4) |
| 3. Pacotes e containers | isolamento lógico e execução de processos | Ex. 9 (texto, 9.2 e Diagrama 5) |
| 3. Pacotes e containers | containers correlacionados com o host | Ex. 9 (9.2 e 9.3), Ex. 12 (12.2, 12.3 e Diagrama 8) |
| 3. Pacotes e containers | solução serial e solução paralela | Ex. 11 (código, 11.1 e Diagrama 7) |
| 3. Pacotes e containers | `multiprocessing.Pool` com chunking | Ex. 11 (código, 11.4 e Gráficos 3 e 4) |
| 3. Pacotes e containers | programa paralelo parametrizado na linha de comando | Ex. 11 (11.1), Ex. 12 (12.4 a 12.6) |
| 4. Python com paralelismo | paralelismo, E/S contínua e asyncio juntos | Ex. 11 (11.2 a 11.4) |
| 4. Python com paralelismo | código, logs e evidências organizados | `src/`, `evidencias/` e Ex. 11 (11.3) |
| 4. Python com paralelismo | documentação técnica de verificação rápida | este relatório, com a tabela da Apresentação |
| 4. Python com paralelismo | telas como evidência, sem substituir a análise | a resposta de cada exercício interpreta os números da tela |
| 4. Python com paralelismo | apresentação em vídeo | dispensada pelo professor (seção "Vídeo de defesa") |

<a id="exercicio-1"></a>

## Exercício 1: Inspeção inicial do sistema e processos ativos

### Teoria

Antes de intervir num sistema, olho quatro coisas: há quanto tempo ele está no ar, quanta CPU está
sendo disputada, quanta memória sobra e quanto disco resta. Todos esses comandos só leem o que o kernel publica em
`/proc` e `/sys`. Dois números enganam com frequência: a memória *free*, que ignora o cache que o
kernel devolve quando precisa (o valor útil é *available*), e o *load average*, que só faz sentido
dividido pelo número de CPUs.

### Comandos e execução

![Figura 1.1. Tarefa 1: data, uptime, carga, CPUs, memória e uso de disco (espaço e inodes)](../evidencias/telas/01-1-estado.png)

![Figura 1.2. Tarefa 2: processos ordenados por memória residente e o resumo do top](../evidencias/telas/01-2-processos.png)

![Figura 1.3. Tarefa 3: processos críticos, a política de reinício de cada um e o registro em arquivo](../evidencias/telas/01-3-criticos.png)

### Resposta

**Estado geral.** O sistema está saudável e ocioso: 39 minutos no ar e carga de 0,03 no último
minuto para 10 CPUs. Dos 15 GiB de memória, 13 GiB estão disponíveis, e o swap não foi usado. O disco
raiz (`/dev/sdf`, ext4) tem 1% ocupado, tanto em espaço quanto em inodes. O disco do Windows, montado
em `/mnt/c` pelo protocolo 9p, está em 77%.

**Processos.** São 36 tarefas, uma em execução (o próprio `top`) e 35 dormindo à espera de evento. O maior consumo de
memória residente é de 32 MiB (`unattended-upgr`), e nenhum processo passa de 1,4% de CPU. As letras
em STAT completam a leitura: `S` dorme, `s` é líder de sessão, `l` tem várias threads, `<` tem
prioridade elevada e `+` está em primeiro plano no terminal.

**Processos críticos.** Considero crítico o processo cuja falta derruba ou cega o sistema:

| Processo | PID | Por que é crítico |
|---|---|---|
| `systemd` (`/sbin/init`) | 1 | primeiro processo; inicia e supervisiona os serviços e adota órfãos; se ele morre, o kernel entra em pânico |
| `systemd-journald` | 44 | recebe os logs do kernel e dos serviços; sem ele, não há diagnóstico |
| `systemd-udevd` | 90 | trata os eventos de dispositivos e cria os nomes em `/dev` |
| `dbus-daemon` | 109 | barramento por onde os serviços conversam, inclusive o `systemctl` com permissões e o logind |
| `systemd-logind` | 118 | sessões, usuários e energia |
| `systemd-resolved` | 84 | resolução de nomes; sem ele, a rede parece fora do ar |
| `rsyslogd` e `cron` | 173 e 108 | importantes, mas o sistema funciona sem eles: logs em texto e tarefas agendadas |

A configuração confirma essa ordem de importância: journald, udevd, logind e resolved têm
`Restart=always`; rsyslog e cron só reiniciam em caso de falha. O D-Bus é a exceção que chama atenção, com
`Restart=no`: todos os clientes perderiam a conexão, e reiniciá-lo sozinho deixaria o sistema num
estado inconsistente. No WSL2 o PID 1 da distribuição roda num namespace de PIDs, então a morte dele
encerraria a distribuição, e não a VM inteira. O retrato completo ficou em `evidencias/arquivos/ex01_estado.txt`.

<a id="exercicio-2"></a>

## Exercício 2: Navegação avançada e inspeção de arquivos do sistema

### Teoria

A hierarquia do Linux separa os arquivos por função: `/etc` guarda configuração, `/var/log` os logs
e `/usr/bin` os programas. A extensão do nome não significa nada para o kernel; o `file` identifica o
tipo pelos primeiros bytes do conteúdo. E abrir um arquivo é um estado do processo: cada arquivo aberto é um
descritor, visível em `/proc/PID/fd` e listado pelo `lsof`.

### Comandos e execução

![Figura 2.1. Tarefa 1: /etc e /var/log, com donos, permissões e os logs mais recentes](../evidencias/telas/02-1-navegacao.png)

![Figura 2.2. Tarefa 2: tipo dos arquivos, leitura sem edição e a prova de que nada mudou](../evidencias/telas/02-2-tipos-conteudo.png)

![Figura 2.3. Tarefa 3: no painel de cima, o less; no de baixo, quem tem o arquivo aberto](../evidencias/telas/02-3-less-lsof.png)

![Figura 2.4. Tarefa 3: leitura contínua com tail -f, recebendo a mensagem enviada do outro painel](../evidencias/telas/02-4-tail-lsof.png)

### Resposta

**Navegação.** Em `/etc`, o `passwd` é legível por todos e o `shadow`, que tem os hashes das senhas,
só por root e pelo grupo `shadow`. Em `/var/log`, os logs do sistema pertencem a `syslog:adm` com modo
640; consigo ler porque meu usuário está no grupo `adm`.

**Tipo e conteúdo.** Entre os arquivos há texto ASCII (`passwd`), dados binários (`localtime`), um executável ELF
(`bash`), um script de shell (`zcat`), um log comprimido (`dpkg.log.2.gz`) e um dispositivo de
caractere (`/dev/null`). Para cada um usei o leitor adequado: `head`, `grep`, `tail`, `zcat` e
`xxd`. Os primeiros bytes do `bash`, `7f 45 4c 46`, são a assinatura ELF que o `file` reconheceu.

**Integridade.** Nenhum comando abriu arquivo para escrita. Como prova, calculei o `sha256sum` antes
e conferi depois: os três responderam `OK`. A leitura do `/etc/shadow` foi recusada, e deixei a
recusa na tela, porque ela é a permissão funcionando.

**Processos de leitura.** O `lsof` mostra os dois lados do mesmo arquivo, o inode 25953:

- o `rsyslogd` (PID 173) com o descritor `7w`, de escrita;
- o `less` (PID 6436) e depois o `tail` (PID 6625) com descritores de leitura, `4r` e `6r`.

O `less` fica em `S+`, parado em `wait_woken`: espera uma tecla e não consome CPU. O `tail -f` fica
com várias threads (`Sl+`), porque o Ubuntu 26.04 usa o coreutils reescrito em Rust, e mostrou a mensagem do
`logger` assim que o rsyslog a gravou. No `/proc/PID/io` dele, `rchar` soma 88.096 bytes lidos e
`read_bytes` é 0: o conteúdo veio da memória (*page cache*), sem nenhum acesso ao disco.

<a id="exercicio-3"></a>

## Exercício 3: Manipulação de arquivos, pipelines e controle de processos

### Teoria

Num pipeline, o shell cria um processo por comando e liga a saída de um à entrada do seguinte por um
*pipe*, um buffer no kernel. Todos rodam ao mesmo tempo e entram no mesmo **grupo de processos**
(PGID). É por isso que o shell trata o pipeline como um único *job* e que um sinal enviado ao grupo
(`kill -SINAL -- -PGID`) atinge os três de uma vez.

### Comandos e execução

![Figura 3.1. Tarefa 1: quem mais escreve no log, quem relata problemas e pacotes instalados por mês](../evidencias/telas/03-1-pipeline.png)

![Figura 3.2. Tarefa 2: o pipeline em segundo plano, com os três processos no mesmo grupo](../evidencias/telas/03-2-segundo-plano.png)

![Figura 3.3. Tarefa 3: STOP, CONT, fg, Ctrl+Z, bg e TERM sobre o grupo](../evidencias/telas/03-3-controle.png)

### Resposta

**O pipeline.** O primeiro extrai o nome do programa de cada linha do syslog e conta: `kernel` (5.694)
e `systemd` (3.261) escrevem mais. Filtrando por `error|fail|warn`, a ordem muda: o `wsl-pro-service` lidera,
com 332 linhas. Ele tenta falar com um agente do Ubuntu Pro que não está instalado no Windows. Não é uma falha
do sistema, mas é o ruído que eu silenciaria primeiro. A terceira consulta usa o mesmo
encadeamento, agora com `zcat` e `awk`, para ler logs comprimidos do `dpkg`.

**Em segundo plano.** O pipeline contínuo observa o syslog e grava só os erros. O `ps` mostra `tail`
(7598), `grep` (7599) e `sed` (7600) com o mesmo PGID, 7598. O `grep` e o `sed` dormem em
`anon_pipe_read`: estão bloqueados lendo um pipe vazio, com 0% de CPU. Em `/proc/7599/fd`, as duas pontas aparecem como `pipe:[83036]` e
`pipe:[83037]`. O `--line-buffered` e o `sed -u` são necessários: sem eles, cada programa seguraria a saída até encher um
bloco, e o arquivo ficaria vazio por muito tempo.

**Controle.** A sequência, resumida no Diagrama 1, foi:

1. `kill -STOP -- -$grupo`: os três passam a `T`, parados em `do_signal_stop`.
2. Com o grupo parado, gerei a "falha simulada 2". O arquivo continuou com 1 linha.
3. `kill -CONT -- -$grupo`: a segunda linha apareceu. Nada se perdeu, porque o dado ficou no syslog e o `tail` retomou a leitura de onde estava.
4. `fg` trouxe o job para o primeiro plano, `Ctrl+Z` o parou e `bg` o devolveu ao segundo plano.
5. `kill -TERM -- -$grupo` encerrou os três, e o `pgrep -g` confirmou que o grupo ficou vazio.

![Diagrama 1. Os três processos do pipeline, ligados por pipes, e o efeito de cada sinal no grupo](assets/diagramas/ex03_grupo.svg)

<a id="exercicio-4"></a>

## Exercício 4: Kernel, abstrações e visualização de processos

### Teoria: camadas entre usuário, kernel e hardware

![Diagrama 2. As camadas entre o usuário, o kernel e o hardware, e o que atravessa cada fronteira](assets/diagramas/ex04_camadas.svg)

A separação é imposta pela própria CPU. O código do usuário roda no nível de privilégio 3: não executa
instruções privilegiadas nem acessa a memória de outro processo. Para abrir um arquivo ou criar um processo, ele faz uma
**chamada de sistema**, que troca a CPU para o nível 0 e entra no kernel por um ponto controlado.

Cada camada esconde a de baixo atrás de uma abstração: a CPU vira **processo**, a memória física vira
**espaço de endereçamento virtual** e o disco vira **arquivo**. O programa chama `read()` do mesmo
jeito para um arquivo ext4, um pipe ou um arquivo do `/sys`; quem sabe a diferença é o VFS e, por fim,
o driver. Cruzar a fronteira tem custo, e boa parte das decisões de desempenho do Ex. 11 vem daí.

O **escalonador** decide quem usa cada CPU. Na classe normal (`SCHED_OTHER`), o kernel 6.18 usa o
EEVDF: cada processo tem um peso, dado pelo `nice`, e recebe CPU na proporção desse peso. Cada passo
de `nice` muda o peso em cerca de 25%. Acima dela ficam as classes de tempo real (`SCHED_FIFO`,
`SCHED_RR`, `SCHED_DEADLINE`) e, com peso mínimo, a `SCHED_IDLE`.

### Comandos e execução

![Figura 4.1. Tarefa 1: tempo em modo usuário e em modo kernel para dois programas opostos](../evidencias/telas/04-1-fronteira.png)

![Figura 4.2. Tarefa 2: classe, prioridade, nice e CPU dos processos; classes disponíveis](../evidencias/telas/04-2-prioridades.png)

![Figura 4.3. Tarefa 3: quatro processos iguais, com pesos diferentes, disputando a CPU 3](../evidencias/telas/04-3-escalonamento.png)

### Resposta

**A fronteira medida.** O `dd` com blocos de 1 byte faz 10 milhões de chamadas de sistema e passa
1,299 s dos seus 2,370 s dentro do kernel. O laço em Python calcula sem pedir nada ao kernel: 3,280 s
em modo usuário e 0,028 s em modo kernel.

**Prioridades.** Das 38 tarefas, 37 estão na classe normal com `nice` 0. A exceção é o
`systemd-journal`, com -1: o serviço de log recebe um pouco mais de CPU para não perder mensagens
quando a máquina está ocupada. A coluna RTPRIO está vazia em todos: não há processo de tempo real. A
prioridade que aparece como 19 no `ps` e 20 no `top` é a mesma, em escalas diferentes.

**Escalonamento na prática.** Prendi quatro laços infinitos iguais na CPU 3 por 20 segundos, com
`taskset`. A única diferença entre eles é o peso:

| Processo | Peso | Fração prevista | %CPU medido | Trocas involuntárias |
|---|---|---|---|---|
| `nice 0` | 1024 | 69,6% | 69,5% | 2.379 |
| `nice 5` | 335 | 22,8% | 22,7% | 1.735 |
| `nice 10` | 110 | 7,5% | 7,4% | 570 |
| `SCHED_IDLE` | 3 | 0,2% | 0,1% | 16 |

![Gráfico 1. CPU medida e CPU prevista pelo peso de cada processo](../evidencias/graficos/ex04_pesos.png)

A previsão é o peso dividido pela soma dos pesos (1.472), e o medido bate com ela. O kernel guarda o
peso multiplicado por 1.024: no `/proc/PID/sched`, 1.048.576 é 1024 × 1024. Os quatro aparecem em estado `R`,
mas uma CPU só executa um por vez: `R` significa executando **ou** pronto na fila. Todas as trocas são involuntárias,
porque nenhum deles cede a CPU; é o relógio do kernel que os interrompe. O `/proc/pressure/cpu` resume a disputa: em 91% dos últimos 10 segundos
havia alguém esperando CPU. Mesmo assim ninguém ficou sem nenhuma, nem o `SCHED_IDLE`: o `nice` distribui CPU, não a proíbe.

<a id="exercicio-5"></a>

## Exercício 5: Infraestrutura de dispositivos e sysfs

### Teoria

O sysfs, montado em `/sys`, é a árvore de objetos do kernel vista como arquivos. `/sys/devices` tem a
topologia real; `/sys/class` e `/sys/block` são links organizados por função. Cada arquivo
guarda um atributo, e o conteúdo é gerado na hora da leitura: não existe em disco. Quando um
dispositivo surge, o kernel emite um *uevent*, e o `systemd-udevd` cria o nome em `/dev` e aplica as regras.

### Comandos e execução

![Figura 5.1. Tarefas 1 e 2: os seis discos, o caminho no barramento, o driver e os contadores](../evidencias/telas/05-1-discos.png)

![Figura 5.2. Tarefas 1 e 2: no painel de cima, os eventos do kernel e do udev; no de baixo, o teclado no sysfs](../evidencias/telas/05-2-teclado.png)

![Figura 5.3. Tarefa 3: processo lendo o sysfs em laço e os processos ligados ao teclado](../evidencias/telas/05-3-leitura.png)

### Resposta

**Armazenamento.** São seis discos, todos `Msft Virtual Disk`. O caminho do `sdf` passa por
`MSFT1000:00`, o barramento virtual do Hyper-V (VMBus): o disco é um arquivo no Windows. O que extraí dele:

- tamanho de 2.147.483.648 setores de 512 bytes, isto é, 1.024 GiB;
- setor lógico de 512 bytes e físico de 4.096: gravações alinhadas em 4 KiB evitam ler antes de escrever;
- escalonador de E/S `none`: quem ordena os acessos é o Windows, e reordená-los aqui seria trabalho dobrado;
- número 8:80, o mesmo que o `ls -l /dev/sdf` mostra: é assim que o arquivo em `/dev` se liga ao driver.

O atributo `rotational=1` não descreve o disco físico; é só o que o disco virtual declara. O sysfs mostra o que o kernel
sabe, e aqui o kernel só conhece o hardware virtual. Tentei também gravar num atributo, `ro`, como usuário comum, e a permissão foi negada.

**Entrada.** O `/sys/class/input` começa vazio: no WSL2, teclado e mouse são lidos pelo Windows. Para
ter um dispositivo de entrada real para o kernel, escrevi um programa que usa o módulo `uinput` e se
apresenta como teclado ([ex05_teclado_virtual.py](../src/ex05_teclado_virtual.py)). O resultado foi
imediato: dois eventos `KERNEL` e, 1 e 33 ms depois, os dois `UDEV` correspondentes. O sysfs passou a
ter `input3`, com nome, barramento `0006` (virtual) e o mapa de teclas `fffff fffffffffffffffe`, em
que cada bit é uma tecla: são os códigos 1 a 83 que o programa declarou.

![Diagrama 3. Do programa ao systemd-logind: o que acontece quando o teclado virtual aparece](assets/diagramas/ex05_teclado.svg)

**Processos associados à leitura.**

- O laço que lê `/sys/block/sdf/stat` usa 99,8% de uma CPU, com 709.581 leituras e 109 MB em `rchar`, mas `read_bytes` é 0. Ler o sysfs não acessa o disco: custa CPU, e quase metade dela (3,34 s de 7,56 s) dentro do kernel.
- O teclado tem três processos ligados a ele: o meu programa, que escreve em `/dev/uinput`; o `cat`, que lê `/dev/input/event0`; e o `systemd-logind`, que abriu o teclado sozinho. Ele vigia as teclas de energia.
- O `head` capturou o dado bruto: cada evento tem 24 bytes, e `0100 2a00 0100 0000` é tipo 1 (tecla), código 42 (Shift esquerdo), valor 1 (apertada). A linha com `2a00 0000 0000` é a tecla solta.

Ao encerrar o programa, o dispositivo sumiu do sysfs, e descarreguei os módulos.

<a id="exercicio-6"></a>

## Exercício 6: Particionamento, sistemas de arquivos e processos associados

### Teoria

Um disco é uma sequência de blocos. A **tabela de partições** (GPT ou MBR) divide essa sequência em
faixas com finalidade própria; o **sistema de arquivos** organiza uma faixa em arquivos e diretórios; e a
**montagem** liga esse conteúdo a um ponto da árvore. A tabela é opcional: um disco inteiro pode ser
formatado direto, e é o que o WSL2 faz.

### Comandos e execução

![Figura 6.1. Tarefa 1: dispositivos de bloco, swap, montagens e a ausência de tabela de partições](../evidencias/telas/06-1-discos.png)

![Figura 6.2. Tarefas 1 e 2: disco GPT de três partições, formatado e montado](../evidencias/telas/06-2-particoes.png)

![Figura 6.3. Tarefa 3: no painel do meio, a gravação contínua; no de baixo, quem usa o disco](../evidencias/telas/06-3-processos.png)

### Resposta

**O que existe.** Os discos do WSL2 não têm partições: o `fdisk` não encontra tabela, e o `blkid`
mostra o ext4 e o swap direto no disco. Cada disco faz o papel que seria de uma partição:

| Disco | Tamanho | Conteúdo | Papel |
|---|---|---|---|
| `sda` | 722,9 MiB | ext4, só leitura | imagem do sistema do próprio WSL; não é montada na minha distribuição |
| `sdb` | 97,4 MiB | ext4, só leitura | módulos e *headers* do kernel da Microsoft |
| `sdc` | 4 GiB | swap | área de troca, sem uso no momento |
| `sdd` | 1 TiB | ext4 | dados do Docker Desktop |
| `sde` | 140 MiB | ext4 | sistema da distribuição `docker-desktop` |
| `sdf` | 1 TiB | ext4, montado em `/` | raiz do Ubuntu |

O tamanho de 1 TiB é o limite do disco virtual, que cresce conforme o uso.

**Particionamento.** Para mostrar partições de verdade sem tocar nesses discos, criei um arquivo de
256 MiB, gravei nele uma tabela GPT e o apresentei ao kernel como disco, com `losetup`. O esquema é o
de uma instalação comum:

```
NAME       SIZE TYPE FSTYPE LABEL PARTTYPENAME     MOUNTPOINT
loop2      256M loop
├─loop2p1   64M part              EFI System
├─loop2p2   32M part swap   troca Linux swap
└─loop2p3  158M part ext4   raiz  Linux filesystem /mnt/ex06
```

| Partição | Papel |
|---|---|
| EFI System | onde o firmware UEFI procura o carregador de boot; numa instalação real é formatada em FAT32. Deixei sem formato, porque o `mkfs.fat` não está instalado e o WSL2 não usa essa partição |
| Linux swap | páginas de memória que o kernel tira da RAM; não tem arquivos |
| Linux filesystem | raiz do sistema; o ext4 usa *journal* para se recuperar de uma queda no meio da gravação |

Dos 158 MiB da última, 132 MiB aparecem no `df`: a diferença é ocupada pelo journal e pelas tabelas
de inodes. O arquivo de 256 MiB ocupa só 17 MiB, porque é esparso.

**Processos que usam o disco.** Com um `dd` gravando de forma síncrona no painel do meio:

- O `fuser -vm` e o `lsof` apontam o mesmo processo, `dd` (PID 13395), com o arquivo `dados` aberto para escrita.
- O `ps` o mostra em `D`, parado em `jbd2_log_wait_commit`: espera o journal do ext4 confirmar a gravação. O estado `D` não é interrompível, e é ele que eleva a carga de um servidor com disco lento.
- O `/proc/PID/io` registra 2,4 MB pedidos e 4,8 MB enviados ao dispositivo: além do dado, cada gravação atualiza metadados.
- Em quatro segundos, o `loop2` recebeu 10 MiB e o `sdf`, 22 MiB. Todo byte do disco em arquivo termina no disco real, que ainda soma o próprio journal.

![Diagrama 4. As partições do disco em arquivo e o caminho de cada gravação até o disco real](assets/diagramas/ex06_disco.svg)

A 324 kB/s, o custo fica claro: com `dsync`, cada bloco de 4 KiB espera a confirmação do anterior. O `umount` foi
recusado com *target is busy* enquanto o `dd` escrevia. Depois de encerrá-lo, desmontei, soltei o
`loop2` e apaguei o arquivo.

<a id="exercicio-7"></a>

## Exercício 7: Inicialização do sistema e systemd

### Teoria

O kernel inicia um único processo, o PID 1, e ele inicia o resto. O systemd descreve cada coisa a
iniciar como uma **unidade** (serviço, socket, timer, montagem) e resolve as dependências até chegar
a um *target*, o estado desejado. Cada serviço roda no seu próprio **cgroup**, então o systemd sabe
quais processos pertencem a ele, mesmo os netos, e quanto consomem.

### Comandos e execução

![Figura 7.1. Tarefa 1: serviços em execução, estado das unidades e a cadeia crítica do boot](../evidencias/telas/07-1-servicos.png)

![Figura 7.2. Tarefa 2: estado e configuração do systemd-journald](../evidencias/telas/07-2-journald.png)

![Figura 7.3. Tarefa 3: processos, memória e CPU do serviço antes e depois de 5.000 mensagens](../evidencias/telas/07-3-monitoramento.png)

![Figura 7.4. Tarefa 3: um serviço temporário morto com SIGKILL e reiniciado pelo systemd](../evidencias/telas/07-4-reinicio.png)

### Resposta

**Serviços ativos.** O sistema está em `running`, sem unidade com falha, e chegou ao
`graphical.target` em 2,180 s. São 13 serviços em execução. A maioria dos 190 arquivos de serviço instalados está em
`static` (124): não são habilitados diretamente, e sim puxados por outra unidade. A cadeia crítica mostra a ordem:
`systemd-udevd`, depois `sysinit`, `sockets`, `basic`, `systemd-logind`, `unattended-upgrades` e `multi-user`.

**Um serviço essencial.** Escolhi o `systemd-journald`. O `status` e o `show` dizem como ele foi protegido:

- `static`, ativado por sockets: os programas já podem mandar log antes de ele estar pronto, e as mensagens esperam no socket;
- `Restart=always` com `WatchdogSec=3min`: se morrer ou travar, o systemd o reinicia;
- `OOMScoreAdjust=-250`: com a memória no fim, é dos últimos a serem mortos;
- `FD Store`: ele guarda as conexões abertas no systemd e, por isso, reinicia sem perder clientes;
- `CapabilityBoundingSet` e `SystemCallFilter`: é root, mas com poderes limitados.

**Processos do serviço.** Medi pelo cgroup, que soma todos os processos da unidade. Com 5.000
mensagens enviadas pelo `logger`, a CPU acumulada foi de 450 para 598 ms: cerca de 29 µs por mensagem. O PID continuou 44, e as 5.000
mensagens estão no journal, cada uma com campos que o próprio journald anota (`_PID`, `_UID`, `_COMM`) e que o programa não consegue falsificar.

**Reinício automático.** Para não derrubar um serviço real, criei um temporário com `systemd-run`.
Depois do `SIGKILL`, ele passou por `activating (auto-restart)`, sem processo, e voltou com outro PID
(15735 → 15853) e `NRestarts=1`. É a diferença entre um processo solto e um serviço: alguém responde por ele.

<a id="exercicio-8"></a>

## Exercício 8: Gerenciamento de pacotes e impacto no sistema

### Teoria

No Ubuntu, o trabalho é dividido em duas camadas. O **apt** conhece os repositórios: resolve
dependências, baixa e confere as assinaturas. O **dpkg** conhece os arquivos: descompacta o `.deb`,
registra o que pertence a cada pacote e executa os *scripts de manutenção* (`preinst`, `postinst`).
Esses scripts rodam como root, e é por isso que a origem do pacote importa: instalar é executar código
de terceiros com poder total.

### Comandos e execução

![Figura 8.1. Tarefas 1 e 2: a distribuição, o gerenciador e a simulação da instalação](../evidencias/telas/08-1-simulacao.png)

![Figura 8.2. Tarefa 3: em cima, os processos criados; embaixo, a instalação real](../evidencias/telas/08-2-processos.png)

![Figura 8.3. Tarefa 3: registro no dpkg.log e no histórico do apt, arquivos e timers instalados](../evidencias/telas/08-3-resultado.png)

### Resposta

**Gerenciador.** O `ID_LIKE=debian` do `/etc/os-release` já indica a família: `apt` 3.2.2 sobre
`dpkg` 1.23.7, com 676 pacotes instalados.

**Simulação.** Escolhi o `sysstat`, que traz o `pidstat` e o `mpstat` usados no Ex. 11. O
`apt-get -s install` roda sem root e mostra o plano: um pacote novo, nenhuma remoção, nenhuma
atualização. As linhas `Inst` e `Conf` são as duas fases do dpkg. A simulação da atualização geral
(`-s upgrade`) não encontrou nada pendente.

**Processos criados.** Depois instalei de verdade. Os processos do apt duram milissegundos e escapam de um `ps` manual, então escrevi um
observador que fotografa a tabela de processos em sequência
([ex08_observar_filhos.sh](../src/ex08_observar_filhos.sh)). A árvore resumida:

| Instante | Processo | Usuário | O que faz |
|---|---|---|---|
| 7 ms | `apt-get install` | root | coordena |
| 680 ms | `/usr/lib/apt/methods/http` | `_apt` | baixa o pacote |
| 3.360 ms | `dpkg-preconfigure` | root | perguntas de configuração |
| 3.603 ms | `dpkg --unpack`, `preinst` | root | descompacta |
| 4.104 ms | `sysstat.postinst`, `ucf` | root | configura e grava `/etc/default/sysstat` |
| 4.266 ms | `deb-systemd-helper`, `systemctl preset` | root | habilita os timers |
| 4.938 ms | `man-db.postinst`, `mandb` | root, `man` | atualiza o índice de manuais (*trigger*) |

![Gráfico 2. Instante em que cada processo da instalação foi visto pela primeira vez](../evidencias/graficos/ex08_instalacao.png)

Dois detalhes mostram cuidado com segurança: o download roda como `_apt`, um usuário sem privilégios,
porque é ele quem fala com a rede; e o `mandb` larga o root e roda como `man`.

O observador trabalha por amostragem, com uma foto a cada 25 ms aproximadamente, e pode perder um processo
que nasça e morra entre duas delas.

**Impacto.** O pacote deixou programas em `/usr/bin` e também um serviço e três timers do systemd, já
habilitados: instalar um programa pode pôr algo para rodar periodicamente. O `dpkg -V` não apontou
nenhum arquivo alterado em relação ao pacote original.

<a id="exercicio-9"></a>

## Exercício 9: Containers, isolamento e monitoramento

### Teoria: o que é um container no Linux

Container não é um objeto do kernel nem uma máquina virtual. É um **processo comum** que o kernel
executa com três restrições combinadas:

- **Namespaces** limitam o que ele *vê*: lista própria de processos (pid), montagens (mnt), rede (net), hostname (uts) e comunicação entre processos (ipc).
- **Cgroups** limitam o que ele *usa*: CPU, memória e número de processos.
- **Sistema de arquivos** próprio: as camadas da imagem, unidas pelo overlayfs, viram o `/` do processo.

A distinção importante é entre isolamento lógico e execução. O isolamento é um filtro aplicado pelo
kernel às respostas que o processo recebe. A execução é a mesma de sempre: mesmo kernel, mesmo
escalonador, mesmas CPUs. Uma VM virtualiza o hardware e inicia outro kernel; um container
compartilha o do host, e por isso inicia em milissegundos e depende dele para a segurança.

### Comandos e execução

![Figura 9.1. Tarefa 2: container com limite de CPU e memória, visto de dentro e de fora](../evidencias/telas/09-1-container.png)

![Figura 9.2. Tarefa 3: o mesmo processo no host: três PIDs, namespaces e cgroup](../evidencias/telas/09-2-host.png)

![Figura 9.3. Tarefa 3: STOP e CONT pelo host; pause, unpause, stop e rm pelo Docker](../evidencias/telas/09-3-controle.png)

### Resposta

**Execução.** O container roda um laço infinito no `busybox`, com `--cpus 0.5 --memory 64m`. De
dentro, ele só vê três processos, o próprio hostname e a própria interface de rede. Mas o `uname -r`
é igual ao do host, porque o kernel é o mesmo.

**Quem é o host aqui.** O `ps` do Ubuntu não encontra o processo (resultado 0). No Docker Desktop, o motor roda em outra
distribuição da mesma VM, a `docker-desktop`, e cada distribuição do WSL2 tem o seu próprio namespace de PIDs.
Abri um shell nela, e lá o processo aparece como outro qualquer. A linha `NSpid` do kernel resume tudo:

```
NSpid:  18259   18164   7
```

É um processo só, com três PIDs: 18259 no host, 18164 para o dockerd (o número que o `docker top`
mostra) e 7 dentro do container.

![Diagrama 5. O mesmo processo visto de três lugares, e os limites que fazem dele um container](assets/diagramas/ex09_pids.svg)

**Isolamento comparado.** Seis dos sete namespaces são diferentes dos do host. O sétimo, `user`, é o
mesmo: root dentro do container é root no host, contido apenas pelas capacidades reduzidas. Por isso
a imagem do Ex. 12 roda com um usuário comum.

**O limite é real.** `--cpus 0.5` virou `50000 100000` no `cpu.max`: 50 ms de CPU a cada 100 ms. Em
216 períodos, o processo foi barrado em 214, e o `docker stats` marca 49,94%.

**Controle.** Dois caminhos, com mecanismos diferentes:

| Ação | Mecanismo | Efeito observado |
|---|---|---|
| `kill -STOP` pelo host | sinal, para um processo | estado `T`, CPU em 0%; o Docker ainda diz `Up` |
| `kill -CONT` pelo host | sinal | volta a `R` e a 50% |
| `docker pause` | congelador do cgroup, para o container inteiro | `frozen 1`; o estado continua `S`, e o processo não percebe |
| `docker stop` | `SIGTERM` e, após 10 s, `SIGKILL` | saiu em 0,29 s com código 143 (128 + 15) |

O encerramento foi rápido por causa do `--init`. O kernel não aplica a ação padrão de um sinal ao PID 1 de
um namespace, então, sem ele, o laço seria o PID 1, ignoraria o `SIGTERM` e só morreria com o
`SIGKILL`. Com o container encerrado, o processo e o cgroup deixaram de existir no host.

<a id="exercicio-10"></a>

## Exercício 10: Processos, sinais e controle manual

### Teoria

Um sinal é uma notificação assíncrona que o kernel entrega a um processo. Para cada um, o processo
pode aceitar a ação padrão, ignorar ou registrar um tratador. Há duas exceções, `SIGKILL` e
`SIGSTOP`, que o kernel aplica sem consultar o processo: são a garantia de que o administrador sempre
consegue parar ou encerrar um programa.

### Comandos e execução

A tarefa longa é um script que conta um passo por segundo, mantém um arquivo de trava e trata `HUP`,
`USR1` e `TERM` ([ex10_tarefa_longa.sh](../src/ex10_tarefa_longa.sh)).

![Figura 10.1. Tarefas 1 e 2: em cima, o processo; embaixo, os sinais enviados](../evidencias/telas/10-1-sinais.png)

![Figura 10.2. Tarefa 3: SIGKILL encerra sem dar chance de limpeza](../evidencias/telas/10-2-kill.png)

### Resposta

| Sinal | O que aconteceu | Evidência |
|---|---|---|
| `STOP` (19) | parou na hora, em `do_signal_stop` | estado `T+`; nenhum passo entre 20:17:28 e 20:17:34 |
| `CONT` (18) | retomou do passo 9, sem perder a contagem | passo 9 às 20:17:34 |
| `USR1` (10) | mostrou o estado e continuou | "passo 12, 16 s desde o início" |
| `HUP` (1) | releu a configuração: o intervalo foi de 1 para 2 s | passos 16, 17 e 18 de 2 em 2 s |
| `TERM` (15) | apagou a trava e saiu | código 143 (128 + 15); a trava sumiu |
| `KILL` (9) | o kernel o encerrou sem avisar | código 137 (128 + 9); **a trava ficou** |

![Diagrama 6. Linha do tempo da execução: os passos do programa e o instante de cada sinal](assets/diagramas/ex10_sinais.svg)

O `/proc/PID/status` já dizia o que esperar. `SigCgt: 14203` é um mapa de bits com os sinais tratados: 1 (HUP), 2 (INT), 10
(USR1), 15 (TERM) e 17 (CHLD). O 9 e o 19 nunca aparecem ali.

A última linha da tabela é a lição prática. Depois do `SIGKILL`, a trava órfã ficou em `/tmp`, e uma nova
execução que a respeitasse se recusaria a iniciar. Por isso a ordem correta é `TERM`, esperar e só
então `KILL`, que é exatamente o que o `docker stop` e o systemd fazem. O programa do Ex. 11 segue a
mesma regra: trata o `TERM`, encerra os workers e registra a interrupção no log.

<a id="exercicio-11"></a>

## Exercício 11: Paralelismo em Python e monitoramento de processos

### Teoria

O círculo de raio 1 ocupa π/4 do quadrado de lado 2. Sorteando pontos uniformes no quadrado, a fração
que cai no círculo estima π/4. O erro cai com a raiz do número de amostras: para ganhar uma casa
decimal, é preciso cem vezes mais pontos. Por isso o cálculo é pesado e, como cada ponto é
independente, fácil de dividir.

Em Python, threads não resolvem: no interpretador padrão, o GIL deixa só uma executar *bytecode* por vez. O `multiprocessing` cria
processos, cada um com o seu interpretador, e o kernel os distribui pelas CPUs. O preço é a
coordenação: cada tarefa é serializada, viaja por um pipe e volta.

### Arquitetura do programa

O programa é um arquivo só, [monte_carlo_pi.py](../src/monte_carlo_pi.py), e usa apenas a biblioteca
padrão. As três atividades que o enunciado pede ficam separadas:

![Diagrama 7. Arquitetura do programa: quem calcula, quem coordena e quem registra](assets/diagramas/ex11_programa.svg)

O processo principal não calcula nada, só coordena; é isso que deixa o laço de eventos livre. O
núcleo é a mesma função nas duas versões, o que torna a comparação justa:

<!-- codigo: monte_carlo_pi.py contar_hits,estimar_pi,executar_serial,executar_bloco -->
```python
def contar_hits(samples_partial, semente):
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

def executar_bloco(indice, samples_partial, semente, caminho_log):
    inicio = time.perf_counter()
    hits = contar_hits(samples_partial, f'{semente}:{indice}')
    anotar(caminho_log, 'worker', f'bloco {indice + 1} concluído: {samples_partial} iterações, {hits} hits, '
                                  f'{time.perf_counter() - inicio:.3f} s')
    return hits, samples_partial, os.getpid()

def executar_serial(samples, semente):
    inicio = time.perf_counter()
    hits = contar_hits(samples, f'{semente}:serial')
    return {'versao': 'serial', 'pi': estimar_pi(hits, samples), 'hits': hits, 'samples': samples,
            'tempo': time.perf_counter() - inicio}
```
<!-- /codigo -->

A versão paralela divide o total em blocos e os entrega ao `Pool`. O log e os monitores rodam no laço
de eventos enquanto os workers calculam:

<!-- codigo: monte_carlo_pi.py planejar_blocos,registrar_progresso,monitorar,executar_paralelo -->
```python
def planejar_blocos(samples=None, n_tasks=None, chunk_size=None):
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

async def registrar_progresso(progresso, caminho_log, barra):
    while True:
        anotar(caminho_log, 'principal', progresso)
        if barra:
            print(f'\r  {progresso}', end='', flush=True)
        await asyncio.sleep(INTERVALO_LOG)

async def monitorar(indice, atrasos):
    intervalo = 0.05 + 0.01 * indice
    while True:
        inicio = time.perf_counter()
        await asyncio.sleep(intervalo)
        atrasos.append((ROTINAS[indice % len(ROTINAS)], time.perf_counter() - inicio - intervalo))

async def executar_paralelo(blocos, workers, semente, caminho_log=None, n_monitores=0, barra=False):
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
```
<!-- /codigo -->

Decisões de projeto:

- **Três parâmetros, dois graus de liberdade.** `samples = n_tasks × chunk_size`. Aceito qualquer par e recuso uma combinação incoerente, em vez de ignorar um deles em silêncio (Figura 11.1).
- **Uma semente por bloco.** O resultado não depende de qual worker pegou cada bloco nem de quantos workers há, então qualquer execução pode ser repetida.
- **Log com um `write()` por linha, em modo append.** Os nove processos escrevem no mesmo arquivo sem trava e sem misturar linhas.
- **Cada monitor mede o próprio atraso**: quanto o `asyncio.sleep` demorou além do pedido. É a prova objetiva de que o laço não ficou bloqueado.

### Comandos e execução

![Figura 11.1. Tarefas 1 e 3: testes, comparação entre as versões e parâmetros recusados](../evidencias/telas/11-1-comparar.png)

![Figura 11.2. Tarefa 4: em cima, a versão paralela em execução; embaixo, os processos e o uso de CPU](../evidencias/telas/11-2-processos.png)

![Figura 11.3. Tarefa 2: o log contínuo, com data, PID e progresso](../evidencias/telas/11-3-log.png)

![Figura 11.4. Tarefa 4: três experimentos: número de workers, tamanho do bloco e coexistência](../evidencias/telas/11-4-experimentos.png)

### Comparação entre as versões

Com 100 milhões de amostras, na mesma execução:

| | Serial | Paralela (10 workers, 100 blocos) |
|---|---|---|
| Tempo total (*wall clock*) | 12,773 s | 2,027 s |
| π estimado | 3,14173224 | 3,14190476 |
| Erro | +0,00014 (0,85 σ) | +0,00031 (1,90 σ) |
| Milhões de amostras por segundo | 7,8 | 49,3 |

A versão paralela foi **6,30 vezes mais rápida**, com 63% de eficiência. As estimativas diferem em
0,00017 porque usam sequências aleatórias diferentes. As duas estão a menos de dois desvios padrão de
π, que é o esperado: o paralelismo muda o tempo, não a precisão.

### Análise técnica

**Múltiplos processos Python.** O `pstree` executado durante o cálculo mostra dez processos além do principal:

```
mc-principal(27711)─┬─python3(27712)
                    └─python3(27713)─┬─mc-worker(27714)
                                     ├─mc-worker(27715)
                                     ...
                                     └─mc-worker(27721)
```

Os workers são netos, não filhos: desde o Python 3.14, o método padrão no Linux é o `forkserver`.
Um processo limpo (27713) faz os `fork`, o que evita copiar as threads do principal; o outro (27712)
controla os recursos compartilhados. No `ps`, os oito workers estão em `R` ao mesmo tempo, cada um numa
CPU diferente (coluna PSR).

**Uso de CPU.** O `pidstat` mediu 100% em cada worker e 3,8% no principal, e o `mpstat` indica 79% da máquina ocupada: 8 de 10 CPUs. A
diferença de natureza aparece nas trocas de contexto: o principal faz 153 voluntárias por segundo,
porque vive esperando eventos, e os workers, nenhuma, porque nunca cedem a CPU.

O log permite reconstruir a rodada da Figura 11.1, com 10 workers. No Gráfico 3, cada faixa azul é um bloco no worker que o
calculou: os dez trabalham ao mesmo tempo, quase sem intervalo entre um bloco e outro, e cada um concluiu 10 blocos. Os losangos são as linhas de
progresso do principal, que saem a cada 0,25 s durante todo o cálculo. O espaço vazio no começo, de 0,12 a 0,15 s, é
o custo de criar o Pool.

![Gráfico 3. Os 100 blocos distribuídos pelos 10 workers e o registro simultâneo do progresso](../evidencias/graficos/ex11_trabalho.png)

**Ganho com mais workers.** Mediana de 5 rodadas, com 40 milhões de amostras:

| Workers | Tempo (s) | Speedup | Eficiência |
|---|---|---|---|
| serial | 2,964 | 1,00 | |
| 1 | 2,916 | 1,02 | 102% |
| 2 | 1,522 | 1,95 | 97% |
| 4 | 0,896 | 3,31 | 83% |
| 5 | 0,768 | 3,86 | 77% |
| 6 | 0,695 | 4,27 | 71% |
| 8 | 0,613 | 4,84 | 60% |
| 10 | 0,585 | 5,06 | 51% |

Com um worker, o tempo é igual ao da serial: nesta escala, o custo do Pool desaparece no ruído. Até dois, o ganho é quase ideal.
Depois a eficiência cai, por dois motivos: as 10 CPUs da VM são 5 núcleos com duas threads cada, que dividem as mesmas
unidades de execução, e o processador reduz a frequência com mais núcleos ativos.

**Por que chunking.** Com 20 milhões de amostras e 10 workers, variei só o número de blocos:

| Blocos | Iterações por bloco | Tempo (s) | CPU do processo principal (s) |
|---|---|---|---|
| 2 | 10.000.000 | 0,818 | 0,008 |
| 10 | 2.000.000 | 0,297 | 0,017 |
| 80 | 250.000 | 0,322 | 0,039 |
| 1.000 | 20.000 | 0,307 | 0,186 |
| 10.000 | 2.000 | 0,427 | 0,438 |
| 100.000 | 200 | 9,330 | 11,874 |

![Gráfico 4. Tempo total e CPU do processo principal conforme o número de blocos](../evidencias/graficos/ex11_blocos.png)

Cada bloco tem um custo fixo de coordenação: serializar, atravessar dois pipes e acordar processos. O chunking
dilui esse custo em muitas iterações. Os extremos mostram os dois lados:

- Com **100.000 blocos** de 200 iterações, o cálculo de cada bloco é menor que o custo de entregá-lo. O processo principal gasta 11,9 s de CPU só coordenando (119 µs por bloco), os workers ficam sem trabalho e o total é 29 vezes maior que o da referência, mais lento até que a versão serial.
- Com **2 blocos**, o custo de coordenação some, mas só dois dos dez workers trabalham.

Entre 10 e 1.000 blocos o tempo é praticamente o mesmo. Adotei 8 blocos por worker como padrão: é barato e deixa folga para equilibrar a
carga, porque um worker mais rápido pega mais blocos. No log da execução longa, cada worker concluiu entre 100 e 103.

**Coexistência entre cálculo, E/S e asyncio.** Com 100 milhões de amostras e 10 workers:

| Caso | Tempo (s) | Atraso do laço: mediana / p99 (ms) |
|---|---|---|
| só o cálculo | 1,395 | |
| cálculo + log | 1,425 | |
| cálculo + 20 tarefas | 1,412 | 0,75 / 4,40 |
| cálculo + log + 20 tarefas | 1,434 | 0,71 / 4,04 |
| cálculo + log + 500 tarefas | 1,448 | 0,67 / 3,62 |
| cálculo dentro do laço (contraexemplo) | | 587 / 677 |

As três atividades convivem porque disputam recursos diferentes. O cálculo usa CPU, em outros
processos; o log é um `write()` curto, que o kernel guarda em memória e grava depois; as tarefas
asyncio passam quase todo o tempo dormindo. O custo de ligar tudo ficou entre 1 e 4% na mediana, menor que a
variação entre rodadas do mesmo caso (1,368 a 1,617 s), então não posso afirmar que seja diferente de zero.

O último caso é o erro que o projeto evita. Com o cálculo dentro de uma corrotina, o laço fica preso
até ele terminar, e as 20 tarefas, que deveriam acordar em até 240 ms, atrasam mais de meio segundo.
`asyncio` é concorrência para quem espera, não paralelismo para quem calcula.

**O log.** A execução longa gerou 974 linhas escritas por nove processos: 166 do principal e cerca de
100 de cada worker. O último `grep` da Figura 11.3 conta as linhas fora do formato: zero.
O mesmo arquivo mostra a estimativa se formando: as 162 leituras de π parcial ficaram dentro da faixa de dois desvios padrão, que
se estreita com a raiz do número de amostras.

![Gráfico 5. π parcial ao longo dos 2,4 bilhões de amostras da execução longa](../evidencias/graficos/ex11_convergencia.png)

**Limite da medição.** O tempo em série mudou entre sessões: 100 milhões de amostras em 12,8 s na Figura 11.1
(7,8 milhões por segundo) e, minutos depois, 40 milhões em 2,96 s na Figura 11.4 (13,5 milhões por
segundo). O código e a semente são os mesmos. O processador tem núcleos rápidos e núcleos econômicos,
e é o Windows que decide onde cada CPU virtual roda; essa é a explicação que considero mais provável, mas de dentro da VM não
consigo confirmá-la. Repeti depois, três vezes seguidas, a comparação da Figura 11.1: de 6,9 a 7,1 s em série, e speedup
de 4,75 a 5,01. O ganho que se repete nesta máquina, portanto, é de cerca de 5 vezes; o 6,30 foi a melhor rodada. Por isso, em cada
experimento, as configurações se alternam a cada rodada e só comparo números da mesma tabela.

<a id="exercicio-12"></a>

## Exercício 12: Integração total: Monte Carlo em Python, paralelismo e containerização

### Teoria

Um container é um grupo de processos comuns do host, com a visão limitada por *namespaces* e o consumo controlado por
*cgroups*. Não há outro kernel nem emulação de CPU, então o código roda nas mesmas CPUs, escalonado pelo mesmo
kernel. É por isso que o `multiprocessing` funciona no container sem nenhuma mudança: cada worker do
Pool continua sendo um processo que o kernel pode pôr em qualquer CPU livre.

A imagem é o pacote: sistema de arquivos em camadas, programa e configuração. O que o container grava fica
numa camada própria e some com o `docker rm`; para sobreviver, o dado precisa de um volume.

### Arquitetura da containerização

![Diagrama 8. A execução em container: parâmetros, imagem, processos com os PIDs de dentro e volume do log](assets/diagramas/ex12_container.svg)

O [Dockerfile](../Dockerfile), sem os comentários e os rótulos:

```
FROM python:3.15-slim-trixie
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
ARG UID=1000
RUN useradd --uid "${UID}" --no-create-home --shell /usr/sbin/nologin aluno \
 && install -d -o aluno -g aluno /app /app/logs
WORKDIR /app
COPY --chown=aluno:aluno src/monte_carlo_pi.py src/experimentos.py ./
USER aluno
ENTRYPOINT ["python3", "monte_carlo_pi.py", "--modo", "paralelo"]
CMD ["--samples", "20000000"]
```

| Decisão | Motivo |
|---|---|
| base `python:3.15-slim` | a mesma série do Python do host, sem compiladores; a imagem ocupa 217 MB em disco (53,8 MB de conteúdo comprimido) |
| nenhum `pip install` | o programa só usa a biblioteca padrão |
| usuário comum, UID 1000 | no Ex. 9 vi que root no container é root no host; e o log no volume nasce com o dono certo |
| `ENTRYPOINT` com o modo paralelo | o container sempre inicia pela versão paralela, sem depender de quem digita o comando |
| `CMD` só com parâmetros | é o padrão, que os argumentos do `docker run` substituem |
| `--init` no `docker run` | um PID 1 mínimo repassa os sinais e recolhe processos órfãos |
| volume em `/app/logs` | o log é gravado direto no host e sobrevive ao container |

### Comandos e execução

![Figura 12.1. Tarefas 1 e 2: o Dockerfile, a construção e a configuração da imagem](../evidencias/telas/12-1-imagem.png)

![Figura 12.2. Tarefas 3 e 4: em cima, o container em execução; embaixo, os processos, o consumo e o log no volume](../evidencias/telas/12-2-container.png)

![Figura 12.3. Tarefa 4: os mesmos processos vistos da distribuição onde o Docker roda, com os três PIDs e o cgroup](../evidencias/telas/12-3-host.png)

![Figura 12.4. Tarefa 3: log persistido sem o container, encerramento por sinal e comparação com a versão serial](../evidencias/telas/12-4-persistencia.png)

![Figura 12.5. Tarefas 4 e 5: a mesma medição no host, no container e no container com o Python do host](../evidencias/telas/12-5-escala.png)

![Figura 12.6. Tarefas 4 e 5: limite de CPU por cota (--cpus 4) e por conjunto (--cpuset-cpus 0-3)](../evidencias/telas/12-6-limites.png)

### Resposta

**Execução parametrizada.** O mesmo container aceitou `--samples`, `--workers`, `--n-tasks` e `--chunk-size` direto no
`docker run`. A rodada longa fez 4,2 bilhões de amostras com 8 workers em 108,9 s e chegou a π ≈ 3,14157570. Com os
parâmetros da Figura 11.1, o container deu os mesmos valores do host, até a última casa: 3,14173224 na serial e
3,14190476 na paralela. O resultado depende da semente e dos blocos, não do ambiente.

**Os processos no host.** O `docker top` mostra oito `mc-worker` em `R`, com 99,5 a 100% de CPU cada. Três ferramentas medem o mesmo
fato em escalas diferentes:

| Ferramenta | Valor | Referência |
|---|---|---|
| `docker top` (`ps`) | 99,8% por worker | 100% é uma CPU |
| `docker stats` | 791,11% no container | 100% é uma CPU: são 7,9 CPUs |
| `top` do BusyBox | 10% por worker | 100% é a máquina toda, com 10 CPUs |

Como no Ex. 9, o `pgrep` do Ubuntu não encontra nenhum deles, porque o Docker Desktop roda em outra distribuição da
mesma VM. Lá, a linha `NSpid` traz os três números de cada processo: um worker é o 24280 no host,
o 24096 para o dockerd e o 10 dentro do container. A última coluna mostra cada worker numa CPU diferente.

**A memória.** Duas medidas, com valores diferentes e as duas corretas. No `docker top`, cada worker tem 25 MiB residentes (25.560 KB), o principal tem 33
MiB, e a soma dos 12 processos dá 281 MiB. O `docker stats` e o cgroup cobram 132 MiB do container inteiro, dos quais 128 MiB
são memória anônima. A diferença são as páginas compartilhadas: os workers nascem de um `fork` do `forkserver` e só copiam a página que alteram
(*copy-on-write*). O RSS conta essas páginas uma vez em cada processo; o cgroup, uma vez só. O total também
não cresceu entre as duas leituras, com 11% e 19% do cálculo, porque cada worker guarda apenas a contagem de hits, e não os
pontos. No host, os mesmos workers ocupam 21 MiB cada (Figura 11.2).

**Persistência.** Removi o container e o log continuou no host, com a linha final da execução. O dono é
`becker`, porque o UID de dentro e o de fora é o mesmo.

**Encerramento.** Com o `docker stop`, o programa recebeu o `SIGTERM`, encerrou o Pool, registrou no log a interrupção em 10,7% e
saiu com 143 (128 + 15).

### Documentação técnica

**Como o paralelismo se manifesta no container.** Sem limites, o container enxerga as 10 CPUs do host e o Pool se comporta
como fora dele: o mesmo `forkserver`, os mesmos workers em `R` e a mesma curva de ganho. O cgroup contabiliza
151,0 s de CPU em modo usuário e 0,3 s em modo kernel: 99,8% do tempo é cálculo em Python.

**Diferenças entre o host e o container.** Mediana de 5 rodadas, com 40 milhões de amostras. Os três ambientes foram
medidos um logo após o outro:

| Workers | Host (s) | Speedup | Container (s) | Speedup | Container com o Python do host (s) | Speedup |
|---|---|---|---|---|---|---|
| serial | 2,869 | 1,00 | 4,926 | 1,00 | 3,027 | 1,00 |
| 1 | 2,878 | 1,00 | 5,038 | 0,98 | 2,890 | 1,05 |
| 2 | 1,539 | 1,86 | 2,684 | 1,84 | 1,602 | 1,89 |
| 4 | 0,886 | 3,24 | 1,572 | 3,13 | 0,921 | 3,29 |
| 5 | 0,783 | 3,66 | 1,409 | 3,50 | 0,778 | 3,89 |
| 6 | 0,698 | 4,11 | 1,257 | 3,92 | 0,734 | 4,12 |
| 8 | 0,613 | 4,68 | 1,114 | 4,42 | 0,626 | 4,84 |
| 10 | 0,570 | 5,04 | 1,002 | 4,92 | 0,591 | 5,12 |

![Gráfico 6. Tempo e speedup por número de workers, no host e no container](../evidencias/graficos/ex12_escala.png)

O container levou 1,7 vez mais tempo, e a conclusão fácil seria que o Docker custa 70%. O terceiro ensaio mostra que não:
montei no container o interpretador do host, somente leitura, e os tempos voltaram ao patamar do host, com diferença
entre −1% e +6%, dentro da variação entre rodadas. O que muda é o Python. O do host foi compilado com Clang, e o da imagem oficial, com GCC.
Não isolei qual opção de compilação explica a diferença; o que o ensaio prova é que ela não vem do isolamento.

O speedup é quase igual nos três casos, porque é uma razão: divide cada ambiente pela sua própria versão serial. Ele mede o paralelismo,
não a velocidade.

**Impacto nos recursos.** Dei ao container o equivalente a quatro CPUs de duas formas, com 100 milhões de amostras:

| | Sem limite | `--cpus 4` | `--cpuset-cpus 0-3` |
|---|---|---|---|
| Mecanismo | | cota: 400 ms de CPU a cada 100 ms | conjunto: só as CPUs 0 a 3 |
| CPUs que o Python vê | 10 | 10 | 4 |
| Workers | 10 | 10 | 4 (padrão do programa) |
| Versão paralela (s) | 2,727 | 5,282 | 4,436 |
| Speedup | 4,54 | 2,39 | 2,81 |
| Atraso do laço: mediana / p99 (ms) | 0,70 / 3,87 | 20,53 / 65,76 | 0,69 / 3,65 |

Com a cota, o programa não sabe do limite: abre 10 workers, que gastam os 400 ms em menos de metade do período e ficam
parados até o próximo. O kernel registrou 49 períodos barrados, e a fase paralela durou cerca de 53. O bloqueio
atinge o container inteiro, inclusive o laço asyncio, que atrasa 29 vezes mais. Com o conjunto, o
`process_cpu_count()` devolve 4, o Pool nasce do tamanho certo e nada é barrado. Na prática: com `--cpus`, é preciso informar
`--workers` também.

**Impacto no monitoramento.** Os processos são visíveis pelo host, mas com outros PIDs. O log registra o PID de dentro (7 e
10 a 17), e quem investiga pelo host precisa da tradução do `NSpid` ou do `docker top`. O relógio também muda: o
container está em UTC e o host em −03:00. Por isso, cada linha do log traz o fuso.

**Impacto no isolamento.** O programa não vê os processos do host, roda sem privilégio e o único diretório do host a que tem acesso é o do log. A separação,
porém, é de visão e de cota, não de máquina: kernel, CPUs e relógio são compartilhados, e
sem `--cpus` ou `--cpuset-cpus` um container pode ocupar a máquina inteira (`cpu.max` igual a `max`).

<a id="video"></a>

## Vídeo de defesa

**O professor Leonardo Silva da Gloria dispensou a entrega do vídeo neste Assessment.** Por isso não há link.
O que o vídeo demonstraria do Exercício 12 está documentado por escrito, com evidência:

| Item pedido para o vídeo | Onde está |
|---|---|
| Construção da imagem | Figura 12.1 |
| Execução pela linha de comando | Figuras 12.2 e 12.4 |
| Monitoramento dos processos no host | Figuras 12.2 e 12.3 |
| Paralelismo e uso de recursos | Figuras 12.2, 12.3, 12.5 e 12.6 |
| Persistência dos logs | Figuras 12.2 e 12.4 |
| Decisões técnicas e impactos | "Arquitetura" e "Documentação técnica" do Exercício 12 |

<a id="referencias"></a>

## Referências

- DOCKER INC. *Docker documentation*: Dockerfile reference; Resource constraints; Volumes. Disponível em: docs.docker.com. Acesso em: 15 dez. 2026.
- KERRISK, M. *The Linux programming interface*: a Linux and UNIX system programming handbook. San Francisco: No Starch Press, 2010.
- LOVE, R. *Linux kernel development*. 3. ed. Upper Saddle River: Addison-Wesley, 2010.
- PYTHON SOFTWARE FOUNDATION. *multiprocessing*: process-based parallelism; *asyncio*: asynchronous I/O. Disponível em: docs.python.org/3. Acesso em: 15 dez. 2026.
- STOICA, I.; ABDEL-WAHAB, H. *Earliest eligible virtual deadline first*: a flexible and accurate mechanism for proportional share resource allocation. Norfolk: Old Dominion University, 1995.
- THE KERNEL DEVELOPMENT COMMUNITY. *The Linux kernel documentation*: EEVDF scheduler; Control group v2; sysfs; uinput. Disponível em: docs.kernel.org. Acesso em: 15 dez. 2026.
- WARD, B. *How Linux works*: what every superuser should know. 3. ed. San Francisco: No Starch Press, 2021.
