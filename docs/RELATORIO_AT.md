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

Executei os 12 exercícios no Ubuntu 26.04.1 LTS, no WSL2 do Windows 11. Cada um traz teoria, comandos executados e
resposta. As telas foram capturadas direto da janela do meu terminal (WezTerm, shell fish), sem recorte nem edição. Quando a
tarefa pede monitoramento em paralelo, um painel executa e o outro observa. O texto completo de cada tela está em
`evidencias/saidas/`.

| Ex. | Tema | Resultado principal |
|---|---|---|
| 1 | Estado do sistema | máquina ociosa, 13 GiB de memória disponível, 1% do disco em uso |
| 2 | Arquivos do sistema | leitura sem edição, comprovada por `sha256sum`; `lsof` mostra quem escreve e quem lê |
| 3 | Pipelines | três processos num grupo, pausados, retomados e encerrados juntos |
| 4 | Kernel e escalonamento | CPU dividida em 69,5 / 22,7 / 7,4%, a proporção dos pesos do `nice` |
| 5 | sysfs | um teclado virtual surge no sysfs, e o `systemd-logind` o abre sozinho |
| 6 | Partições | disco GPT montado do zero; gravação seguida do processo até o disco |
| 7 | systemd | `systemd-journald` medido pelo cgroup; serviço morto volta sozinho |
| 8 | Pacotes | simulação, instalação real e os processos que o `apt-get` criou |
| 9 | Containers | um processo com três PIDs; limite de CPU imposto pelo cgroup |
| 10 | Sinais | seis sinais, cada um com o efeito medido |
| 11 | Monte Carlo paralelo | 12,773 s em série e 2,027 s com 10 workers: 6,30 vezes mais rápido |
| 12 | Monte Carlo em container | mesmas estimativas do host; 4,92 vezes mais rápido com 10 workers |

Este relatório também pode ser lido como página, e o código e as evidências estão no repositório:

https://andrebecker84.github.io/dr2-at-linux-python-paralelismo/

https://github.com/andrebecker84/dr2-at-linux-python-paralelismo

Decisões que valem para o trabalho todo:

- **Root só onde é preciso:** carregar módulo do kernel, particionar e instalar pacote. O prompt mostra quem executou, `becker@` ou `root@`.
- **WSL2:** é um kernel Linux real numa VM, com systemd como PID 1. Os discos são virtuais, não há teclado na VM (Ex. 5) e o Docker Desktop roda em outra distribuição (Ex. 9 e 12).
- **Nenhum disco real é alterado:** o Ex. 6 particiona um disco em arquivo.
- **Tempos:** os experimentos usam a mediana de 5 rodadas, e só comparo números da mesma tabela (motivo no Ex. 11).

<a id="rubrica"></a>

## Onde cada critério da rubrica é atendido

| Competência | Critério | Evidência |
|---|---|---|
| 1. Linha de comando | data, uptime, memória e disco | Ex. 1 (Figura 1.1) |
| 1. Linha de comando | processos com PID, usuário, CPU e memória | Ex. 1 (1.2, 1.3 e Diagrama 1), Ex. 4 (4.2), Ex. 11 (11.2) |
| 1. Linha de comando | navegar até configuração, logs e binários | Ex. 2 (2.1 e 2.2) |
| 1. Linha de comando | manipular arquivos preservando a integridade | Ex. 2 (`sha256sum`), Ex. 3, Ex. 6 (disco em arquivo) |
| 1. Linha de comando | camadas entre usuário, kernel e hardware | Ex. 4 (Diagrama 4, texto e 4.1) |
| 2. Hardware e dispositivos | investigar dispositivos pelo sysfs | Ex. 5 (5.1, 5.2 e Diagrama 5) |
| 2. Hardware e dispositivos | armazenamento, partições e sistemas de arquivos | Ex. 6 (6.1, 6.2 e Diagrama 6) |
| 2. Hardware e dispositivos | correlacionar dispositivos e processos | Ex. 5 (5.3), Ex. 6 (6.3) |
| 2. Hardware e dispositivos | gerenciador de pacotes | Ex. 8 (8.1 a 8.3 e Gráfico 2) |
| 2. Hardware e dispositivos | estado de serviços do systemd | Ex. 7 (7.1 a 7.4 e Diagrama 7) |
| 3. Pacotes e containers | isolamento lógico e execução de processos | Ex. 9 (texto, 9.2 e Diagrama 8) |
| 3. Pacotes e containers | containers correlacionados com o host | Ex. 9 (9.2 e 9.3), Ex. 12 (12.2, 12.3 e Diagrama 11) |
| 3. Pacotes e containers | solução serial e solução paralela | Ex. 11 (código, 11.1 e Diagrama 10) |
| 3. Pacotes e containers | `multiprocessing.Pool` com chunking | Ex. 11 (código, 11.4 e Gráfico 4) |
| 3. Pacotes e containers | programa paralelo parametrizado na linha de comando | Ex. 11 (11.1), Ex. 12 (12.4 a 12.6) |
| 4. Python com paralelismo | paralelismo, E/S contínua e asyncio juntos | Ex. 11 (11.2 a 11.4 e Gráfico 5) |
| 4. Python com paralelismo | código, logs e evidências organizados | `src/`, `evidencias/` e Ex. 11 (11.3) |
| 4. Python com paralelismo | documentação técnica de verificação rápida | este relatório, com a tabela da Apresentação |
| 4. Python com paralelismo | telas como evidência, sem substituir a análise | a resposta de cada exercício interpreta os números da tela |
| 4. Python com paralelismo | apresentação em vídeo | dispensada pelo professor (seção "Vídeo de defesa") |

<a id="exercicio-1"></a>

## Exercício 1: Inspeção inicial do sistema e processos ativos

### Teoria

Tempo no ar, CPU, memória e disco mostram se o sistema está estável. Os comandos só leem dados do kernel, a maior
parte em `/proc`. Dois números enganam: a memória *free* ignora o cache que o kernel devolve quando precisa (o
valor útil é *available*), e o *load average* só faz sentido dividido pelo número de CPUs.

### Comandos e execução

![Figura 1.1. Tarefa 1: data, uptime, carga, CPUs, memória e uso de disco (espaço e inodes)](../evidencias/telas/01-1-estado.png)

![Figura 1.2. Tarefa 2: processos ordenados por memória residente e o resumo do top](../evidencias/telas/01-2-processos.png)

![Figura 1.3. Tarefa 3: processos críticos, a política de reinício de cada um e o registro em arquivo](../evidencias/telas/01-3-criticos.png)

### Resposta

**Estado geral.** O sistema está ocioso e saudável: 39 minutos no ar, carga de 0,03 para 10 CPUs, 13 dos 15 GiB de memória
disponíveis, swap sem uso e 1% do disco raiz ocupado, em espaço e em inodes.

**Processos.** São 36 tarefas: uma em execução (o próprio `top`) e 35 dormindo. O maior consumo de memória é de 32 MiB
(`unattended-upgr`), e nenhum processo passa de 1,4% de CPU.

**Processos críticos.** São aqueles cuja falta derruba ou cega o sistema:

| Processo | PID | Por que é crítico |
|---|---|---|
| `systemd` (`/sbin/init`) | 1 | inicia e supervisiona os serviços e adota órfãos; sem ele, o sistema cai |
| `systemd-journald` | 44 | recebe os logs do kernel e dos serviços |
| `systemd-resolved` | 84 | resolve nomes; sem ele, a rede parece fora do ar |
| `systemd-udevd` | 90 | trata eventos de dispositivos e cria os nomes em `/dev` |
| `dbus-daemon` | 109 | barramento por onde os serviços conversam |
| `systemd-logind` | 118 | sessões, usuários e energia |

A política de reinício confirma a ordem de importância. O `cron` e o `rsyslogd` são úteis, mas o sistema funciona sem eles.

![Diagrama 1. Os processos críticos sob o PID 1 e a política de reinício de cada um](assets/diagramas/ex01_criticos.svg)

<a id="exercicio-2"></a>

## Exercício 2: Navegação avançada e inspeção de arquivos do sistema

### Teoria

O Linux separa os arquivos por função: configuração em `/etc`, logs em `/var/log`, programas em `/usr/bin`. O tipo vem do
conteúdo, não da extensão: o `file` lê os primeiros bytes. Cada arquivo aberto é um descritor do processo, visível em
`/proc/PID/fd` e no `lsof`.

### Comandos e execução

![Figura 2.1. Tarefa 1: /etc e /var/log, com donos, permissões e os logs mais recentes](../evidencias/telas/02-1-navegacao.png)

![Figura 2.2. Tarefa 2: tipo dos arquivos, leitura sem edição e a prova de que nada mudou](../evidencias/telas/02-2-tipos-conteudo.png)

![Figura 2.3. Tarefa 3: no painel de cima, o less; no de baixo, quem tem o arquivo aberto](../evidencias/telas/02-3-less-lsof.png)

![Figura 2.4. Tarefa 3: leitura contínua com tail -f, recebendo a mensagem enviada do outro painel](../evidencias/telas/02-4-tail-lsof.png)

### Resposta

**Navegação.** Em `/etc`, o `passwd` é legível por todos; o `shadow`, que guarda os hashes das senhas, só por root e pelo
grupo `shadow`. Em `/var/log`, os logs são de `syslog:adm`, modo 640, e eu os leio por estar no grupo `adm`.

**Tipo e conteúdo.** Identifiquei texto, binário, executável ELF, script, log comprimido e dispositivo de caractere, e li
cada um com a ferramenta adequada: `head`, `grep`, `tail`, `zcat` e `xxd`. Os bytes `7f 45 4c 46` do `bash` são a
assinatura ELF.

**Integridade.** Nenhum arquivo foi aberto para escrita, e o `sha256sum` de antes e depois deu `OK` nos três. A leitura do
`/etc/shadow` foi recusada: é a permissão funcionando.

**Processos de leitura.** O `lsof` mostra os dois lados do mesmo arquivo: o `rsyslogd` escreve (`7w`), o `less` e o `tail` leem
(`4r` e `6r`). O `tail -f` leu 88.096 bytes (`rchar`) com `read_bytes` igual a 0: o conteúdo veio da memória, não do disco.

![Diagrama 2. Quem escreve e quem lê o /var/log/syslog, e de onde vêm os dados](assets/diagramas/ex02_leitura.svg)

<a id="exercicio-3"></a>

## Exercício 3: Manipulação de arquivos, pipelines e controle de processos

### Teoria

Num pipeline, o shell cria um processo por comando e liga a saída de um à entrada do seguinte por um *pipe*, um buffer no
kernel. Todos rodam ao mesmo tempo, no mesmo **grupo de processos** (PGID). Por isso um sinal enviado ao grupo
(`kill -SINAL -- -PGID`) atinge os três de uma vez.

### Comandos e execução

![Figura 3.1. Tarefa 1: quem mais escreve no log, quem relata problemas e pacotes instalados por mês](../evidencias/telas/03-1-pipeline.png)

![Figura 3.2. Tarefa 2: o pipeline em segundo plano, com os três processos no mesmo grupo](../evidencias/telas/03-2-segundo-plano.png)

![Figura 3.3. Tarefa 3: STOP, CONT, fg, Ctrl+Z, bg e TERM sobre o grupo](../evidencias/telas/03-3-controle.png)

### Resposta

**O pipeline.** No syslog, `kernel` (5.694 linhas) e `systemd` (3.261) escrevem mais. Filtrando por `error|fail|warn`, quem
lidera é o `wsl-pro-service`, com 332 linhas: ele procura um agente do Ubuntu Pro que não está instalado no Windows. É
ruído, não falha.

**Em segundo plano.** O pipeline contínuo grava só os erros do syslog. `tail` (7598), `grep` (7599) e `sed` (7600) têm o mesmo
PGID, 7598. O `grep` e o `sed` dormem em `anon_pipe_read`, com 0% de CPU: esperam dados num pipe vazio.

**Controle.** A sequência está no Diagrama 3:

1. `kill -STOP -- -$grupo`: os três passam a `T`, e uma nova falha no syslog não chega ao arquivo.
2. `kill -CONT -- -$grupo`: a linha aparece. Nada se perdeu, porque o `tail` retomou de onde estava.
3. `fg`, `Ctrl+Z` e `bg`: o job vai ao primeiro plano, para e volta ao segundo.
4. `kill -TERM -- -$grupo`: os três terminam, e o `pgrep -g` confirma o grupo vazio.

![Diagrama 3. Os três processos do pipeline, ligados por pipes, e o efeito de cada sinal no grupo](assets/diagramas/ex03_grupo.svg)

<a id="exercicio-4"></a>

## Exercício 4: Kernel, abstrações e visualização de processos

### Teoria: camadas entre usuário, kernel e hardware

![Diagrama 4. As camadas entre o usuário, o kernel e o hardware, e o que atravessa cada fronteira](assets/diagramas/ex04_camadas.svg)

**Usuário.** O programa roda no nível 3 da CPU: não executa instruções privilegiadas nem acessa a memória de outro
processo. Para abrir um arquivo ou criar um processo, faz uma **chamada de sistema** (LOVE, 2010).

**Kernel.** Roda no nível 0 e esconde o hardware atrás de abstrações: a CPU vira **processo**, a memória física vira **espaço
de endereçamento virtual** e o disco vira **arquivo**. O mesmo `read()` serve para ext4, pipe ou `/sys`, porque o VFS
escolhe a implementação.

**Hardware.** Só o kernel o acessa, por meio dos drivers, e ele responde com interrupções.

**Escalonador.** Decide quem usa cada CPU. Na classe normal (`SCHED_OTHER`), o kernel 6.18 usa o EEVDF: cada processo recebe CPU
na proporção do seu peso, dado pelo `nice` (STOICA; ABDEL-WAHAB, 1995). Acima dela ficam as classes de tempo real (`SCHED_FIFO`, `SCHED_RR` e
`SCHED_DEADLINE`); com peso mínimo, a `SCHED_IDLE`.

### Comandos e execução

![Figura 4.1. Tarefa 1: tempo em modo usuário e em modo kernel para dois programas opostos](../evidencias/telas/04-1-fronteira.png)

![Figura 4.2. Tarefa 2: classe, prioridade, nice e CPU dos processos; classes disponíveis](../evidencias/telas/04-2-prioridades.png)

![Figura 4.3. Tarefa 3: quatro processos iguais, com pesos diferentes, disputando a CPU 3](../evidencias/telas/04-3-escalonamento.png)

### Resposta

**A fronteira medida.** O `dd` com blocos de 1 byte faz 10 milhões de chamadas de sistema e passa 1,299 s dos seus 2,370 s no
kernel. O laço em Python não pede nada ao kernel: 3,280 s em modo usuário e 0,028 s em modo kernel.

**Prioridades.** Das 38 tarefas, 37 têm `nice` 0. A exceção é o `systemd-journal`, com −1, para não perder mensagens com a
máquina ocupada. Não há processo de tempo real: a coluna RTPRIO está vazia.

**Escalonamento na prática.** Prendi quatro laços iguais na CPU 3 por 20 segundos. Só o peso, dado pelo `nice`, muda:

![Gráfico 1. CPU medida e CPU prevista pelo peso de cada processo](../evidencias/graficos/ex04_pesos.png)

A previsão é o peso dividido pela soma dos pesos (1.472), e a medição confirma: o `nice 0` recebeu 69,5%, contra 69,6% previstos. Os quatro aparecem em `R`, que significa
executando **ou** pronto na fila. As trocas são involuntárias: é o kernel que os interrompe. Em 91% dos últimos 10
segundos havia alguém esperando CPU (`/proc/pressure/cpu`), mas nenhum processo ficou sem ela.

<a id="exercicio-5"></a>

## Exercício 5: Infraestrutura de dispositivos e sysfs

### Teoria

O sysfs, montado em `/sys`, mostra os objetos do kernel como arquivos: `/sys/devices` tem a topologia real; `/sys/class` e
`/sys/block` são links por função. Cada arquivo é um atributo, gerado na hora da leitura. Quando um dispositivo surge,
o kernel emite um *uevent*, e o `systemd-udevd` cria o nome em `/dev` (THE KERNEL DEVELOPMENT COMMUNITY, 2026).

### Comandos e execução

![Figura 5.1. Tarefas 1 e 2: os seis discos, o caminho no barramento, o driver e os contadores](../evidencias/telas/05-1-discos.png)

![Figura 5.2. Tarefas 1 e 2: no painel de cima, os eventos do kernel e do udev; no de baixo, o teclado no sysfs](../evidencias/telas/05-2-teclado.png)

![Figura 5.3. Tarefa 3: processo lendo o sysfs em laço e os processos ligados ao teclado](../evidencias/telas/05-3-leitura.png)

### Resposta

**Armazenamento.** São seis discos `Msft Virtual Disk`, ligados ao barramento virtual do Hyper-V. Do `sdf`, a raiz, extraí:

| Atributo | Valor | Significado |
|---|---|---|
| tamanho | 2.147.483.648 setores de 512 bytes | 1.024 GiB |
| setor lógico / físico | 512 / 4.096 bytes | gravações alinhadas em 4 KiB são mais eficientes |
| escalonador de E/S | `none` | quem ordena os acessos é o Windows |
| número | 8:80 | liga `/dev/sdf` ao driver |

**Entrada.** O `/sys/class/input` começa vazio, porque o Windows é que lê o teclado. Para ter um dispositivo real para o
kernel, escrevi um teclado virtual com o módulo `uinput`
([ex05_teclado_virtual.py](../src/ex05_teclado_virtual.py)). Surgiram dois eventos `KERNEL` e, 1 e 33 ms depois, os `UDEV`
correspondentes. O sysfs passou a mostrar o `input3`, com nome, barramento `0006` (virtual) e mapa de teclas.

![Diagrama 5. Do programa ao systemd-logind: o que acontece quando o teclado virtual aparece](assets/diagramas/ex05_teclado.svg)

**Processos associados à leitura.**

- **Disco:** o laço que lê `/sys/block/sdf/stat` usa 99,8% de uma CPU, com 709.581 leituras e `read_bytes` igual a 0. Ler o sysfs custa CPU, não disco.
- **Teclado:** o meu programa escreve em `/dev/uinput`, o `cat` lê `/dev/input/event0`, e o `systemd-logind` (PID 118) o abriu sozinho, para vigiar as teclas de energia.

<a id="exercicio-6"></a>

## Exercício 6: Particionamento, sistemas de arquivos e processos associados

### Teoria

A **tabela de partições** (GPT ou MBR) divide o disco em faixas; o **sistema de arquivos** organiza uma faixa em arquivos e
diretórios; a **montagem** liga esse conteúdo à árvore. A tabela é opcional: o WSL2 formata o disco inteiro, sem ela.

### Comandos e execução

![Figura 6.1. Tarefa 1: dispositivos de bloco, swap, montagens e a ausência de tabela de partições](../evidencias/telas/06-1-discos.png)

![Figura 6.2. Tarefas 1 e 2: disco GPT de três partições, formatado e montado](../evidencias/telas/06-2-particoes.png)

![Figura 6.3. Tarefa 3: no painel do meio, a gravação contínua; no de baixo, quem usa o disco](../evidencias/telas/06-3-processos.png)

### Resposta

**O que existe.** Os discos do WSL2 não têm partições: o ext4 e o swap estão direto no disco. Cada disco faz o papel de uma
partição:

| Disco | Tamanho | Conteúdo | Papel |
|---|---|---|---|
| `sda` | 722,9 MiB | ext4, só leitura | imagem do sistema do próprio WSL |
| `sdb` | 97,4 MiB | ext4, só leitura | módulos e *headers* do kernel |
| `sdc` | 4 GiB | swap | área de troca, sem uso |
| `sdd` | 1 TiB | ext4 | dados do Docker Desktop |
| `sde` | 140 MiB | ext4 | sistema da distribuição `docker-desktop` |
| `sdf` | 1 TiB | ext4, montado em `/` | raiz do Ubuntu |

**Particionamento.** Para mostrar partições sem tocar nesses discos, criei um arquivo de 256 MiB com tabela GPT e o
apresentei ao kernel com `losetup`:

| Partição | Tamanho | Papel |
|---|---|---|
| EFI System | 64 MiB | onde o firmware UEFI procura o carregador de boot; ficou sem formato, porque o WSL2 não a usa |
| Linux swap | 32 MiB | páginas de memória que o kernel tira da RAM |
| Linux filesystem | 158 MiB | raiz em ext4, com *journal* para se recuperar de uma queda durante a gravação |

**Processos que usam o disco.** Com um `dd` em gravação síncrona:

- `fuser` e `lsof` apontam o mesmo processo, o `dd` (PID 13395), com o arquivo aberto para escrita.
- Ele fica em `D`, não interrompível, à espera do journal do ext4 (`jbd2_log_wait_commit`). Por isso grava a só 324 kB/s.
- Em quatro segundos, o `loop2` recebeu 10 MiB e o `sdf`, 22 MiB: tudo termina no disco real, que soma o próprio journal.

![Diagrama 6. As partições do disco em arquivo e o caminho de cada gravação até o disco real](assets/diagramas/ex06_disco.svg)

O `umount` foi recusado (*target is busy*) enquanto o `dd` escrevia. Depois de encerrá-lo, desmontei e apaguei o arquivo.

<a id="exercicio-7"></a>

## Exercício 7: Inicialização do sistema e systemd

### Teoria

O kernel inicia só o PID 1, o systemd, que inicia o resto. Ele descreve cada item como uma **unidade** (serviço, socket, timer,
montagem) e resolve as dependências até um *target*, o estado desejado. Cada serviço roda no seu **cgroup**, e assim o
systemd sabe quais processos são dele e quanto consomem (WARD, 2021).

### Comandos e execução

![Figura 7.1. Tarefa 1: serviços em execução, estado das unidades e a cadeia crítica do boot](../evidencias/telas/07-1-servicos.png)

![Figura 7.2. Tarefa 2: estado e configuração do systemd-journald](../evidencias/telas/07-2-journald.png)

![Figura 7.3. Tarefa 3: processos, memória e CPU do serviço antes e depois de 5.000 mensagens](../evidencias/telas/07-3-monitoramento.png)

![Figura 7.4. Tarefa 3: um serviço temporário morto com SIGKILL e reiniciado pelo systemd](../evidencias/telas/07-4-reinicio.png)

### Resposta

**Serviços ativos.** São 13 em execução, nenhuma unidade com falha, e o `graphical.target` foi atingido em 2,180 s
(Diagrama 7).

**Um serviço essencial.** Escolhi o `systemd-journald`. A configuração mostra como ele é protegido:

| Propriedade | Efeito |
|---|---|
| ativação por socket | as mensagens esperam no socket até ele estar pronto |
| `Restart=always`, `WatchdogSec=3min` | se morrer ou travar, o systemd o reinicia |
| `OOMScoreAdjust=-250` | é dos últimos a serem mortos por falta de memória |
| `CapabilityBoundingSet`, `SystemCallFilter` | é root, mas com poderes limitados |

**Processos do serviço.** O serviço tem um processo, o PID 44. Com 5.000 mensagens enviadas pelo `logger`, a CPU do cgroup foi
de 450 para 598 ms: cerca de 29 µs por mensagem.

**Reinício automático.** Criei um serviço temporário com `systemd-run` e o matei com `SIGKILL`. Ele voltou sozinho, com outro
PID (15735 → 15853) e `NRestarts=1`. Essa é a diferença entre um processo solto e um serviço.

![Diagrama 7. A cadeia crítica do boot e o serviço que o systemd reinicia](assets/diagramas/ex07_boot.svg)

<a id="exercicio-8"></a>

## Exercício 8: Gerenciamento de pacotes e impacto no sistema

### Teoria

O **apt** cuida dos repositórios: resolve dependências, baixa e confere assinaturas. O **dpkg** cuida dos arquivos:
descompacta o `.deb`, registra o conteúdo e executa os scripts do pacote (`preinst`, `postinst`) como root. Por isso a
origem importa: instalar é executar código de terceiros com poder total.

### Comandos e execução

![Figura 8.1. Tarefas 1 e 2: a distribuição, o gerenciador e a simulação da instalação](../evidencias/telas/08-1-simulacao.png)

![Figura 8.2. Tarefa 3: em cima, os processos criados; embaixo, a instalação real](../evidencias/telas/08-2-processos.png)

![Figura 8.3. Tarefa 3: registro no dpkg.log e no histórico do apt, arquivos e timers instalados](../evidencias/telas/08-3-resultado.png)

### Resposta

**Gerenciador.** `apt` 3.2.2 sobre `dpkg` 1.23.7, com 676 pacotes instalados.

**Simulação.** O `apt-get -s install sysstat` roda sem root e mostra o plano: um pacote novo, nenhuma remoção e nenhuma
atualização. O `-s upgrade` não encontrou nada pendente.

**Processos criados.** Depois instalei de verdade. Os processos duram milissegundos, então escrevi um observador que
fotografa a tabela de processos a cada 25 ms, aproximadamente
([ex08_observar_filhos.sh](../src/ex08_observar_filhos.sh)):

| Instante | Processo | Usuário | O que faz |
|---|---|---|---|
| 7 ms | `apt-get install` | root | coordena |
| 680 ms | `/usr/lib/apt/methods/http` | `_apt` | baixa o pacote, sem privilégio |
| 3.360 ms | `dpkg-preconfigure` | root | perguntas de configuração |
| 3.603 ms | `dpkg --unpack`, `preinst` | root | descompacta |
| 4.104 ms | `sysstat.postinst`, `ucf` | root | configura |
| 4.266 ms | `deb-systemd-helper`, `systemctl preset` | root | habilita os timers |
| 4.938 ms | `man-db.postinst`, `mandb` | root, `man` | atualiza o índice de manuais |

![Gráfico 2. Instante em que cada processo da instalação foi visto pela primeira vez](../evidencias/graficos/ex08_instalacao.png)

**Impacto.** Além dos programas, o pacote deixou um serviço e três timers já habilitados: instalar pode pôr algo para rodar
periodicamente. O `dpkg -V` não apontou arquivo alterado.

<a id="exercicio-9"></a>

## Exercício 9: Containers, isolamento e monitoramento

### Teoria: o que é um container no Linux

Container é um **processo comum**, que o kernel executa com três restrições (DOCKER INC., 2026):

- **Namespaces** limitam o que ele *vê*: processos, montagens, rede, hostname e comunicação entre processos.
- **Cgroups** limitam o que ele *usa*: CPU, memória e número de processos.
- **Sistema de arquivos** próprio: as camadas da imagem, unidas pelo overlayfs, viram o seu `/`.

O isolamento é lógico, um filtro sobre o que o processo enxerga. A execução é a de sempre: mesmo kernel, mesmo escalonador,
mesmas CPUs. Já uma VM virtualiza o hardware e inicia outro kernel.

### Comandos e execução

![Figura 9.1. Tarefa 2: container com limite de CPU e memória, visto de dentro e de fora](../evidencias/telas/09-1-container.png)

![Figura 9.2. Tarefa 3: o mesmo processo no host: três PIDs, namespaces e cgroup](../evidencias/telas/09-2-host.png)

![Figura 9.3. Tarefa 3: STOP e CONT pelo host; pause, unpause, stop e rm pelo Docker](../evidencias/telas/09-3-controle.png)

### Resposta

**Execução.** O container roda um laço infinito no `busybox`, com `--cpus 0.5 --memory 64m`. De dentro, ele vê só três
processos e o próprio hostname, mas o `uname -r` é igual ao do host: o kernel é o mesmo.

**No host.** O `ps` do Ubuntu não o encontra, porque o Docker Desktop roda em outra distribuição da mesma VM, a
`docker-desktop`. Lá ele aparece como um processo qualquer, com três PIDs na linha `NSpid` do `/proc`: 18259 no host, 18164
para o dockerd e 7 dentro do container.

![Diagrama 8. O mesmo processo visto de três lugares, e os limites que fazem dele um container](assets/diagramas/ex09_pids.svg)

**Isolamento.** Seis dos sete namespaces são diferentes dos do host. O `user` é o mesmo: root no container é root no
host, só que com capacidades reduzidas. Por isso a imagem do Ex. 12 usa um usuário comum.

**Limite.** `--cpus 0.5` vira 50 ms de CPU a cada 100 ms no `cpu.max`. O processo foi barrado em 214 de 216 períodos, e o
`docker stats` marca 49,94%.

**Controle.** Pelo host ou pelo Docker:

| Ação | Mecanismo | Efeito observado |
|---|---|---|
| `kill -STOP` pelo host | sinal, para um processo | estado `T`, CPU em 0%; o Docker ainda diz `Up` |
| `kill -CONT` pelo host | sinal | volta a `R` e a 50% |
| `docker pause` | congelador do cgroup, para o container inteiro | `frozen 1`; o processo não percebe |
| `docker stop` | `SIGTERM` e, após 10 s, `SIGKILL` | saiu em 0,29 s com código 143 (128 + 15) |

A saída foi rápida por causa do `--init`. Sem ele, o laço seria o PID 1 do namespace, que ignora o `SIGTERM` quando não o
trata, e só morreria com o `SIGKILL`.

<a id="exercicio-10"></a>

## Exercício 10: Processos, sinais e controle manual

### Teoria

Um sinal é uma notificação assíncrona que o kernel entrega a um processo, que pode aceitar a ação padrão, ignorar ou
tratar. As exceções são `SIGKILL` e `SIGSTOP`, que o kernel aplica sem consultar o processo (KERRISK, 2010).

### Comandos e execução

A tarefa longa é um script que conta um passo por segundo, mantém um arquivo de trava e trata `HUP`, `USR1` e `TERM`
([ex10_tarefa_longa.sh](../src/ex10_tarefa_longa.sh)).

![Figura 10.1. Tarefas 1 e 2: em cima, o processo; embaixo, os sinais enviados](../evidencias/telas/10-1-sinais.png)

![Figura 10.2. Tarefa 3: SIGKILL encerra sem dar chance de limpeza](../evidencias/telas/10-2-kill.png)

### Resposta

| Sinal | O que aconteceu | Evidência |
|---|---|---|
| `STOP` (19) | parou na hora | estado `T+`; nenhum passo entre 20:17:28 e 20:17:34 |
| `CONT` (18) | retomou sem perder a contagem | passo 9 às 20:17:34 |
| `USR1` (10) | mostrou o estado e continuou | "passo 12, 16 s desde o início" |
| `HUP` (1) | releu a configuração: intervalo de 1 para 2 s | passos 16, 17 e 18 de 2 em 2 s |
| `TERM` (15) | apagou a trava e saiu | código 143 (128 + 15) |
| `KILL` (9) | o kernel o encerrou sem avisar | código 137 (128 + 9); **a trava ficou** |

![Diagrama 9. Linha do tempo da execução: os passos do programa e o instante de cada sinal](assets/diagramas/ex10_sinais.svg)

A trava órfã impediria uma nova execução que a respeitasse. Por isso a ordem correta é `TERM`, esperar e só então `KILL`, como
fazem o `docker stop` e o systemd.

<a id="exercicio-11"></a>

## Exercício 11: Paralelismo em Python e monitoramento de processos

### Teoria

O círculo de raio 1 ocupa π/4 do quadrado de lado 2, então a fração dos pontos sorteados que cai nele estima π/4. O erro cai
com a raiz do número de amostras: uma casa decimal a mais exige cem vezes mais pontos. O cálculo é pesado (*CPU-bound*)
e, como os pontos são independentes, fácil de dividir.

Threads não resolvem, porque o GIL deixa só uma executar *bytecode* por vez. O `multiprocessing` cria processos, que o kernel
distribui pelas CPUs. O preço é a coordenação: cada tarefa é serializada, viaja por um pipe e volta (PYTHON SOFTWARE FOUNDATION, 2026).

### Arquitetura do programa

O programa é um arquivo só, [monte_carlo_pi.py](../src/monte_carlo_pi.py), com a biblioteca padrão. O processo principal não
calcula, só coordena, e isso deixa o laço de eventos livre:

![Diagrama 10. Arquitetura do programa: quem calcula, quem coordena e quem registra](assets/diagramas/ex11_programa.svg)

O núcleo é a mesma função nas duas versões, o que torna a comparação justa:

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

Na versão paralela, o `Pool` recebe os blocos, e o log e os monitores rodam no laço de eventos:

<!-- codigo: monte_carlo_pi.py registrar_progresso,monitorar,executar_paralelo -->
```python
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

- **Parâmetros:** `samples = n_tasks × chunk_size`. Aceito qualquer par e recuso uma combinação incoerente.
- **Uma semente por bloco:** o resultado não depende de quantos workers há nem de quem pegou cada bloco.
- **Log com um `write()` por linha, em modo append:** vários processos escrevem no mesmo arquivo sem misturar linhas.
- **Cada monitor mede o próprio atraso:** é a prova de que o laço não ficou bloqueado.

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

A versão paralela foi **6,30 vezes mais rápida**, com 63% de eficiência. As estimativas diferem porque usam sequências
aleatórias diferentes, e as duas estão a menos de dois desvios padrão de π: o paralelismo muda o tempo, não a precisão.

### Análise técnica

**Múltiplos processos Python.** O `pstree`, durante o cálculo com 8 workers:

```
mc-principal(27711)─┬─python3(27712)
                    └─python3(27713)─┬─mc-worker(27714)
                                     ├─mc-worker(27715)
                                     ...
                                     └─mc-worker(27721)
```

Os workers são netos do principal, porque desde o Python 3.14 quem faz os `fork` no Linux é um processo auxiliar, o
`forkserver` (27713). No `ps`, os oito estão em `R` ao mesmo tempo, cada um numa CPU.

**Uso de CPU.** O `pidstat` mediu 100% em cada worker e 3,8% no principal. O principal faz 153 trocas voluntárias de contexto por
segundo, porque vive esperando; os workers, nenhuma, porque nunca cedem a CPU. O Gráfico 3 reconstrói pelo log a rodada com
10 workers: todos calculam ao mesmo tempo, e o progresso é gravado a cada 0,25 s. O vazio inicial, de até 0,15 s, é o custo
de criar o Pool.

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

Até dois workers, o ganho é quase ideal. Depois a eficiência cai: as 10 CPUs da VM são 5 núcleos com duas threads cada, e o
processador reduz a frequência com mais núcleos ativos.

**Por que chunking.** Com 20 milhões de amostras e 10 workers, variei só o número de blocos:

![Gráfico 4. Tempo total e CPU do processo principal conforme o número de blocos](../evidencias/graficos/ex11_blocos.png)

Cada bloco tem um custo fixo de coordenação, e o chunking o dilui em muitas iterações:

- **Blocos demais (100.000, de 200 iterações):** entregar o bloco custa mais que calculá-lo. O principal gasta 11,9 s de CPU coordenando, e o total é 29 vezes o da referência de 80 blocos.
- **Blocos de menos (2):** só dois dos dez workers trabalham.

Entre 10 e 1.000 blocos, o tempo quase não muda. O padrão do programa é 8 blocos por worker, com folga para equilibrar a carga.

**Coexistência entre cálculo, E/S e asyncio.** Com 100 milhões de amostras e 10 workers:

![Gráfico 5. Tempo e atraso do laço com cálculo, log e tarefas asyncio juntos](../evidencias/graficos/ex11_coexistencia.png)

As três atividades convivem porque disputam recursos diferentes: o cálculo usa CPU em outros processos, o log é um `write()`
curto em memória e as tarefas asyncio passam o tempo dormindo. O custo de ligar tudo, de 1 a 4%, é menor que a variação
entre rodadas, e o laço atrasa só 0,71 ms na mediana. No contraexemplo, o cálculo dentro de uma corrotina prende o laço por mais de meio segundo: `asyncio` é
concorrência para quem espera, não paralelismo para quem calcula.

**O log.** A execução longa gerou 974 linhas de nove processos, nenhuma fora do formato. As 162 leituras parciais de π ficaram
dentro de dois desvios padrão:

![Gráfico 6. π parcial ao longo dos 2,4 bilhões de amostras da execução longa](../evidencias/graficos/ex11_convergencia.png)

**Limite da medição.** A velocidade da máquina variou entre sessões: a versão serial fez 7,8 milhões de amostras por segundo na
Figura 11.1 e 13,5 milhões na Figura 11.4. A causa provável é o Windows, que decide onde cada CPU virtual roda, mas não
consigo confirmá-la de dentro da VM. Ao repetir a comparação três vezes, o speedup ficou entre 4,75 e 5,01. O ganho típico,
portanto, é de cerca de 5 vezes; o 6,30 foi a melhor rodada.

<a id="exercicio-12"></a>

## Exercício 12: Integração total: Monte Carlo em Python, paralelismo e containerização

### Teoria

No container, cada worker do `Pool` continua sendo um processo do mesmo kernel, que pode rodar em qualquer CPU livre. Por isso o
`multiprocessing` funciona sem nenhuma mudança. A imagem reúne sistema de arquivos, programa e configuração. O que o
container grava some com o `docker rm`; para sobreviver, precisa de um volume.

### Arquitetura da containerização

![Diagrama 11. A execução em container: parâmetros, imagem, processos com os PIDs de dentro e volume do log](assets/diagramas/ex12_container.svg)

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
| base `python:3.15-slim` | mesma série do Python do host, sem compiladores; 217 MB em disco |
| usuário comum, UID 1000 | root no container é root no host (Ex. 9); o log nasce com o dono certo |
| `ENTRYPOINT` com o modo paralelo | o container sempre inicia pela versão paralela |
| `CMD` só com parâmetros | é o padrão, que os argumentos do `docker run` substituem |
| `--init` no `docker run` | um PID 1 mínimo repassa os sinais e recolhe órfãos |
| volume em `/app/logs` | o log é gravado no host e sobrevive ao container |

### Comandos e execução

![Figura 12.1. Tarefas 1 e 2: o Dockerfile, a construção e a configuração da imagem](../evidencias/telas/12-1-imagem.png)

![Figura 12.2. Tarefas 3 e 4: em cima, o container em execução; embaixo, os processos, o consumo e o log no volume](../evidencias/telas/12-2-container.png)

![Figura 12.3. Tarefa 4: os mesmos processos vistos da distribuição onde o Docker roda, com os três PIDs e o cgroup](../evidencias/telas/12-3-host.png)

![Figura 12.4. Tarefa 3: log persistido sem o container, encerramento por sinal e comparação com a versão serial](../evidencias/telas/12-4-persistencia.png)

![Figura 12.5. Tarefas 4 e 5: a mesma medição no host, no container e no container com o Python do host](../evidencias/telas/12-5-escala.png)

![Figura 12.6. Tarefas 4 e 5: limite de CPU por cota (--cpus 4) e por conjunto (--cpuset-cpus 0-3)](../evidencias/telas/12-6-limites.png)

### Resposta

**Execução parametrizada.** O container aceitou `--samples`, `--workers`, `--n-tasks` e `--chunk-size` direto no `docker run`. Com os
parâmetros da Figura 11.1, deu os mesmos valores do host até a última casa: 3,14173224 na serial e 3,14190476 na paralela.

**Processos no host.** O `docker top` mostra o principal e oito `mc-worker` em `R`, com 99,5 a 100% de CPU cada. O
`docker stats` soma 791,11%, ou 7,9 CPUs. Na distribuição do Docker, o `NSpid` liga os números: um mesmo worker é o 24280
no host, o 24096 para o dockerd e o 10 dentro do container.

**Memória.** Cada worker tem 25 MiB residentes, e a soma dos 12 processos dá 281 MiB, mas o `docker stats` cobra 132 MiB do
container inteiro. A diferença são as páginas compartilhadas após o `fork` (*copy-on-write*): o RSS as conta em cada
processo; o cgroup, uma vez só. O total não cresceu durante o cálculo, porque cada worker guarda só a contagem de hits.

![Gráfico 7. A memória do container somada por processo e medida pelo cgroup](../evidencias/graficos/ex12_memoria.png)

**Persistência e encerramento.** Removi o container, e o log continuou no host, com dono `becker`. Com o `docker stop`, o
programa recebeu o `SIGTERM`, encerrou o Pool, registrou a interrupção no log e saiu com 143.

### Documentação técnica

**Como o paralelismo se manifesta no container.** Sem limites, como no host: o Python vê as 10 CPUs, o `forkserver` cria os mesmos
workers e o ganho segue a mesma curva. O cgroup contabiliza 151,0 s de CPU em modo usuário e 0,3 s em modo kernel: quase tudo
é cálculo.

**Diferenças entre o host e o container.** Mediana de 5 rodadas, com 40 milhões de amostras:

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

![Gráfico 8. Tempo e speedup por número de workers, no host e no container](../evidencias/graficos/ex12_escala.png)

O container levou 1,7 vez mais tempo, mas a causa não é o isolamento: com o interpretador do host montado dentro dele, os
tempos voltaram ao patamar do host (entre −1% e +6%). O que muda é a compilação do Python, com Clang no host e GCC na imagem
oficial; não isolei qual opção pesa. O speedup é quase igual nos três casos.

**Impacto nos recursos.** Dei ao container o equivalente a quatro CPUs de duas formas, com 100 milhões de amostras:

| | Sem limite | `--cpus 4` | `--cpuset-cpus 0-3` |
|---|---|---|---|
| Mecanismo | | cota: 400 ms de CPU a cada 100 ms | conjunto: só as CPUs 0 a 3 |
| CPUs que o Python vê | 10 | 10 | 4 |
| Workers | 10 | 10 | 4 (padrão do programa) |
| Versão paralela (s) | 2,727 | 5,282 | 4,436 |

![Gráfico 9. Efeito de limitar a CPU por cota e por conjunto](../evidencias/graficos/ex12_limites.png)

Com a cota, o Python não percebe o limite: abre 10 workers, que esgotam os 400 ms antes do fim do período, e tudo para,
inclusive o laço asyncio. Com o conjunto, o Pool nasce do tamanho certo. Na prática, `--cpus` pede `--workers`.

**Impacto no monitoramento.** O host vê os processos com outros PIDs; o `NSpid` faz a tradução. O container usa UTC,
por isso o log traz o fuso.

**Impacto no isolamento.** O programa não vê os processos do host, roda sem privilégio e só acessa a pasta do log. Mas kernel e
CPUs são compartilhados: sem limite, ele pode ocupar a máquina inteira.

<a id="video"></a>

## Vídeo de defesa

**O professor Leonardo Silva da Gloria dispensou a entrega do vídeo neste Assessment.** O que ele
demonstraria do Exercício 12 está documentado aqui:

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

- DOCKER INC. *Docker documentation*: Dockerfile reference; Resource constraints; Volumes. 2026. Disponível em: https://docs.docker.com/. Acesso em: 15 dez. 2026.
- KERRISK, M. *The Linux programming interface*: a Linux and UNIX system programming handbook. San Francisco: No Starch Press, 2010.
- LOVE, R. *Linux kernel development*. 3. ed. Upper Saddle River: Addison-Wesley, 2010.
- PYTHON SOFTWARE FOUNDATION. *multiprocessing*: process-based parallelism; *asyncio*: asynchronous I/O. 2026. Disponível em: https://docs.python.org/3/. Acesso em: 15 dez. 2026.
- STOICA, I.; ABDEL-WAHAB, H. *Earliest eligible virtual deadline first*: a flexible and accurate mechanism for proportional share resource allocation. Norfolk: Old Dominion University, 1995.
- THE KERNEL DEVELOPMENT COMMUNITY. *The Linux kernel documentation*: EEVDF scheduler; Control group v2; sysfs; uinput. 2026. Disponível em: https://docs.kernel.org/. Acesso em: 15 dez. 2026.
- WARD, B. *How Linux works*: what every superuser should know. 3. ed. San Francisco: No Starch Press, 2021.
