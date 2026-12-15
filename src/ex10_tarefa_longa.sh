#!/usr/bin/env bash
# Exercício 10: tarefa longa que conta um passo por segundo e reage a sinais.
#
#     bash ex10_tarefa_longa.sh
#
# HUP   relê a "configuração" (troca o intervalo)        USR1  mostra o estado, sem parar
# TERM  apaga a trava e sai com 143                      STOP, CONT e KILL: o kernel não deixa tratar
trava=/tmp/ex10_tarefa_longa.trava
passo=0
intervalo=1

agora()     { date +%T; }
encerrar()  { rm -f "$trava"; echo "$(agora)  SIGTERM: trava removida no passo $passo, saindo"; exit 143; }
recarregar() { intervalo=$(( intervalo == 1 ? 2 : 1 )); echo "$(agora)  SIGHUP: novo intervalo de $intervalo s"; }
informar()  { echo "$(agora)  SIGUSR1: passo $passo, $SECONDS s desde o início"; }

trap encerrar TERM
trap recarregar HUP
trap informar USR1

echo $$ > "$trava"
echo "$(agora)  PID $$ iniciado, trava em $trava"
while true; do
    passo=$((passo + 1))
    echo "$(agora)  passo $passo"
    # O trap só roda entre comandos: com o sleep em segundo plano, o wait devolve o controle assim que o sinal chega.
    sleep "$intervalo" & espera=$!
    wait "$espera" || kill "$espera" 2>/dev/null
done
