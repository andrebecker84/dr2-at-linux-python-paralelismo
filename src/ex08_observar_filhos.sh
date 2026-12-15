#!/usr/bin/env bash
# Exercício 8: espera um processo aparecer e registra todos os descendentes que ele cria até terminar.
#
#     bash ex08_observar_filhos.sh apt-get
#
# Os processos do apt duram milésimos de segundo. O script tira uma foto da tabela de processos atrás da outra
# e mostra os descendentes na ordem em que apareceram. Se o mesmo pai repete um comando, só a primeira vez aparece.
set -u
alvo="${1:?uso: $0 nome-do-processo}"

echo "esperando o processo $alvo..."
until raiz=$(pgrep -o -x "$alvo"); do sleep 0.02; done
inicio=$(date +%s%N)

printf '%8s %8s %8s  %-9s %s\n' 'T (ms)' PID PPID USUÁRIO COMANDO
while [ -d "/proc/$raiz" ]; do
    ms=$(( ($(date +%s%N) - inicio) / 1000000 ))
    # A raiz e, em cadeia, todo processo cujo pai já é conhecido (o ps lista os pais antes dos filhos).
    ps -eo pid=,ppid=,user=,args= --sort=start_time,pid | awk -v raiz="$raiz" -v ms="$ms" '
        $1 == raiz || ($2 in d) {
            d[$1]; pid = $1; ppid = $2; u = $3
            $1 = $2 = $3 = ""; sub(/^ +/, "")
            printf "%8d %8d %8d  %-9s %s\n", ms, pid, ppid, u, $0
        }'
    sleep 0.01
done | awk '$5 !~ /^\[/ && !visto[$3 " " $5 " " $6]++ { print substr($0, 1, 118); fflush() }'
echo "$alvo terminou"
