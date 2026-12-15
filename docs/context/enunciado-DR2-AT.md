# DR2 · Assessment: enunciado

Sistemas Operacionais com Linux e Python · Bloco Ciência da Computação · Infnet · 26E4_2 · Prof. Leonardo Silva da Gloria

Texto do enunciado publicado no Moodle, na íntegra.

> **Vídeo de defesa:** o professor dispensou a entrega do vídeo. Os trechos sobre o vídeo foram mantidos só para preservar
> o enunciado original.

## Introdução
Este Assessment avalia sua capacidade de operar o sistema operacional Linux por meio da linha de comando, compreender como o Linux interage com hardware e dispositivos e desenvolver programas em Python com paralelismo, integrando esses conhecimentos em cenários técnicos de alta complexidade.
Agora é o momento de demonstrar domínio técnico. Siga cuidadosamente as instruções de cada exercício e capture screenshots após a execução de cada tarefa, pois eles servirão como evidência objetiva do seu trabalho.

## Exercício 1: Inspeção inicial do sistema e processos ativos

### Contexto

Em ambientes profissionais de desenvolvimento e operação, engenheiros frequentemente precisam inspecionar rapidamente o estado de um sistema Linux antes de qualquer intervenção técnica. Isso inclui compreender o uso de memória, espaço em disco e processos ativos, garantindo que o ambiente esteja estável para execução de aplicações críticas. Essa habilidade é fundamental para diagnóstico inicial, troubleshooting e tomada de decisão segura em produção.

### Tarefa

1. Utilize comandos de terminal para identificar data, uptime, uso de memória e uso de disco do sistema.
2. Liste os processos ativos, identificando PID, usuário, consumo de CPU e memória.
3. Capture evidências do estado do sistema e explique, em texto, quais processos são críticos para o funcionamento básico do sistema.

## Exercício 2: Navegação avançada e inspeção de arquivos do sistema

### Contexto

O domínio do file system Linux é essencial para desenvolvedores avançados, especialmente ao investigar configurações, logs e binários. A navegação correta e a leitura segura de arquivos permitem compreender o comportamento do sistema sem comprometer sua integridade.

### Tarefa

1. Navegue até diretórios do sistema contendo arquivos de configuração e logs.
2. Utilize comandos adequados para identificar o tipo de arquivos e visualizar seu conteúdo sem editá-los.
3. Em paralelo, monitore os processos relacionados à leitura desses arquivos e registre evidências.

## Exercício 3: Manipulação de arquivos, pipelines e controle de processos

### Contexto

A combinação de comandos por meio de pipelines é uma das características mais poderosas do Linux. Em cenários reais, engenheiros utilizam pipelines para filtrar grandes volumes de dados e automatizar análises, muitas vezes enquanto controlam processos em execução.

### Tarefa

1. Crie um pipeline que filtre informações relevantes a partir de arquivos de log.
2. Execute o pipeline em segundo plano e monitore o processo criado.
3. Demonstre como controlar a execução desse processo via terminal.

## Exercício 4: Kernel, abstrações e visualização de processos

### Contexto

Compreender como o kernel gerencia processos e recursos é fundamental para engenharia de sistemas. Essa compreensão permite interpretar corretamente informações exibidas por ferramentas de monitoramento e diagnosticar gargalos de desempenho.

### Tarefa

1. Explique, em texto técnico, as camadas de abstração entre usuário, kernel e hardware.
2. Utilize ferramentas de terminal para visualizar processos e suas prioridades.
3. Relacione processos observados com conceitos de escalonamento do kernel.

## Exercício 5: Infraestrutura de dispositivos e sysfs

### Contexto

O Linux expõe informações detalhadas sobre dispositivos por meio de estruturas como o sysfs. Saber navegar e interpretar esses dados é essencial para diagnóstico de hardware, especialmente em sistemas embarcados e servidores.

### Tarefa

1. Navegue pela estrutura sysfs para identificar dispositivos de armazenamento e entrada.
2. Extraia informações relevantes sobre esses dispositivos.
3. Monitore processos associados à leitura dessas informações.

## Exercício 6: Particionamento, sistemas de arquivos e processos associados

### Contexto

Gerenciar discos e sistemas de arquivos é uma atividade crítica em ambientes de produção. Operações desse tipo exigem cuidado extremo e compreensão clara das ferramentas envolvidas, bem como atenção aos processos que interagem com o armazenamento.

### Tarefa

1. Liste dispositivos de armazenamento e partições existentes.
2. Explique, em texto, o papel de cada partição identificada.
3. Identifique processos que acessam dispositivos de armazenamento durante a inspeção.

## Exercício 7: Inicialização do sistema e systemd

### Contexto

A inicialização do Linux e o gerenciamento de serviços por systemd são aspectos centrais da administração moderna de sistemas. Desenvolvedores precisam compreender como serviços são iniciados, monitorados e controlados.

### Tarefa

1. Liste serviços ativos gerenciados pelo systemd.
2. Inspecione o estado de um serviço essencial do sistema.
3. Monitore processos associados a esse serviço.

## Exercício 8: Gerenciamento de pacotes e impacto no sistema

### Contexto

Ferramentas de gerenciamento de pacotes fazem parte da cadeia de suprimentos de software. Cada instalação ou remoção impacta o sistema e pode gerar processos temporários relevantes.

### Tarefa

1. Identifique o gerenciador de pacotes da distribuição utilizada.
2. Simule a instalação ou atualização de um pacote.
3. Monitore os processos criados durante essa operação.

## Exercício 9: Containers, isolamento e monitoramento

### Contexto

Containers são amplamente utilizados para isolar aplicações e padronizar ambientes. Para engenheiros, é essencial compreender como containers se relacionam com processos do host.

### Tarefa

1. Explique o conceito de container no contexto do Linux.
2. Execute um container simples.
3. Visualize e controle os processos associados ao container no host.

## Exercício 10: Processos, sinais e controle manual

### Contexto

O controle direto de processos por sinais é uma habilidade clássica e ainda extremamente relevante. Em situações críticas, engenheiros precisam pausar, retomar ou encerrar processos manualmente.

### Tarefa

1. Inicie um processo de longa duração via terminal.
2. Envie sinais apropriados para controlar sua execução.
3. Registre evidências e explique os efeitos observados.

## Exercício 11: Paralelismo em Python e monitoramento de processos

### Contexto

Simulações Monte Carlo são exemplos clássicos de problemas CPU-bound e embarrassingly parallel, amplamente utilizados em engenharia e ciência de dados. Implementar esse tipo de algoritmo em paralelo exige compreender o custo de criação e coordenação de processos, o impacto do particionamento do trabalho e a correspondência entre código Python e processos gerenciados pelo sistema operacional. Além disso, aplicações reais frequentemente combinam computação intensiva, operações contínuas de I/O e tarefas concorrentes de monitoramento. Este exercício avalia sua capacidade de implementar paralelismo correto em Python e de analisar seu comportamento em um ambiente Linux real.

### Tarefa

1. Implemente a aproximação de π por Monte Carlo, conforme a estratégia a seguir:
   * Gerar pontos (x, y) com distribuição uniforme no intervalo (-1, 1)
   * Contar hits tais que x**2 + y**2 <= 1
   * Estimar pi = 4 * hits / total
O programa deve conter duas versões do algoritmo:
   * Versão serial, executada em um único processo, sem uso de paralelismo.
   * Versão paralela, utilizando multiprocessing.Pool com divisão do trabalho em blocos (chunking), na qual:
      * Cada worker executa um bloco com samples_partial iterações.
      * O número de blocos (n_tasks) e o tamanho do bloco (chunk_size) são parâmetros configuráveis via linha de comando.

2. Durante a execução da versão paralela:
   * Gere continuamente um arquivo de log local, atualizado ao longo da execução, contendo ao menos:
      * Identificação temporal
      * Progresso da simulação
      * PID do processo responsável pela escrita.
   * Execute, em paralelo à simulação, no mínimo 20 tarefas assíncronas utilizando asyncio, simulando rotinas de monitoramento (por exemplo, asyncio.sleep), garantindo que essas tarefas não bloqueiem a execução do cálculo principal.
3. Execute o programa exclusivamente via linha de comando, apresentando uma comparação explícita entre:
   * O tempo total de execução (wall clock) da versão serial e da versão paralela.
   * O valor estimado de π obtido em cada versão.
4. Monitore o sistema durante a execução paralela e produza uma análise técnica, em texto, abordando obrigatoriamente:
   * Evidências de múltiplos processos Python em execução simultânea.
   * O comportamento de uso de CPU dos processos workers durante o cálculo.
   * A justificativa técnica do uso de chunking para redução de overhead.
   * O impacto da coexistência entre computação intensiva, I/O contínuo e tarefas assíncronas no comportamento geral do programa.

## Exercício 12: Integração total: Monte Carlo em Python, paralelismo e containerização

### Contexto

Em ambientes profissionais modernos, aplicações computacionalmente intensivas são frequentemente executadas dentro de containers, mantendo isolamento, reprodutibilidade e controle do ambiente de execução. Para o engenheiro de software ou de computação, não basta escrever código paralelo eficiente: é necessário compreender como processos paralelos se comportam dentro de um container, como interagem com o kernel do host e como operações de I/O e monitoramento se manifestam em um ambiente isolado. Este exercício integra todos os conceitos da disciplina, exigindo domínio simultâneo de Linux, Python paralelo, monitoramento de processos e Docker.

### Tarefa

1. Reaproveite obrigatoriamente o programa desenvolvido no Exercício 11, responsável pela aproximação de π por Monte Carlo (versões serial e paralela, com chunking, logging contínuo e tarefas assíncronas), e prepare-o para execução dentro de um container Docker.
2. Crie um Dockerfile que:
   *  Utilize uma imagem base Linux adequada para execução de Python.
   * Copie o código do Monte Carlo para o container.
   * Defina corretamente o diretório de trabalho e o comando de execução via linha de comando.
   * Permita a configuração dos parâmetros do programa (ex.: samples, workers, n_tasks) no momento da execução do container.
3. Execute o container via linha de comando, garantindo que:
   * O programa seja executado no modo paralelo.
   * O arquivo de log gerado pela aplicação seja persistido fora do container (ex.: via volume).
   * Os processos Python criados dentro do container sejam observáveis e monitoráveis a partir do host.
4. Durante a execução do container:
   * Monitore, no sistema host, os processos associados ao container, identificando o processo principal e os workers.
   * Observe e registre o uso de CPU e memória dos processos durante a simulação Monte Carlo.
5. Produza uma documentação técnica, em texto, abordando obrigatoriamente:
   * A arquitetura adotada para containerização do programa.
   * Como o paralelismo implementado no Exercício 11 se manifesta dentro do container.
   * Diferenças observadas entre a execução nativa (host) e a execução containerizada.
   * Impactos do uso de Docker no monitoramento, no isolamento e no consumo de recursos.

## Entrega

### Evidências e formato de entrega

1. Os screenshots devem ser tratados exclusivamente como evidência objetiva de execução, e não como o produto principal do Assessment. A avaliação terá como foco:
   * Os arquivos de código-fonte e textos técnicos produzidos  
   * A organização, clareza e consistência das informações apresentadas  
   * A coerência entre implementação, resultados obtidos e análise técnica  
   * A capacidade do aluno de explicar e justificar sua própria execução no vídeo  
2. O PDF final deve permitir ao professor verificar de forma rápida e objetiva:
   * Que todas as tarefas do Assessment foram implementadas conforme solicitado  
   * Que as execuções apresentadas correspondem aos exercícios propostos  
   * Que os resultados obtidos são tecnicamente coerentes  
   * Que o fluxo lógico e a progressão dos exercícios foram seguidos corretamente  
3. O vídeo é obrigatório e constitui parte central da avaliação. Nele, o aluno deve:
   *  Apresentar todo o Assessment (Exercícios 1 a 12), explicando de forma sintética o objetivo e a solução adotada em cada etapa  
   * Demonstrar, em detalhes, a execução do Exercício 12, incluindo:
      * Construção da imagem Docker  
      * Execução do container via linha de comando  
      * Monitoramento dos processos no host  
      * Evidências do paralelismo, do uso de recursos e da persistência dos logs  
   * Explicar as principais decisões técnicas e os impactos observados durante a execução containerizada  

O vídeo deve permitir confirmar o domínio prático real do aluno sobre todas as competências avaliadas neste Assessment, funcionando como elemento de validação técnica final.

### Orientações para Defesa do Trabalho em Vídeo

1. Utilize uma ferramenta adequada: É preciso que apareça a tela com seu trabalho e a imagem da sua webcam. Uma sugestão de ferramenta gratuita online para estudantes é o [Loom](https://www.loom.com/). Caso prefira, existe também a opção de baixar a ferramenta [OBS](https://obsproject.com/pt-br/download), dentre outras.
2. Escolha um local adequado: Grave em um ambiente calmo, sem ruídos ou distrações, para garantir boa qualidade de áudio e foco durante a defesa.
3. Webcam ligada: Certifique-se de que a webcam esteja ativada, com boa iluminação e enquadrando você de forma clara e centralizada.
4. Revise o vídeo: Assista à gravação para verificar se o vídeo e o áudio estão bons.
5. Salve o vídeo no Google Drive: Após a gravação, faça o upload do arquivo para o seu Google Drive de aluno Infnet.
6. Altere as permissões de acesso: Configure o compartilhamento do vídeo para "qualquer pessoa com o link" poder visualizar. Copie o link gerado e envie conforme as instruções da atividade.
