# Monte Carlo do Exercício 11 num container.
#
#   docker build -t dr2-at-montecarlo:1.0 .
#   docker run --rm --init -v "$PWD/logs:/app/logs" dr2-at-montecarlo:1.0 --samples 40000000 --workers 8 --n-tasks 80
#
# Debian com Python 3.15, a mesma série do host. A variante slim não traz compiladores nem ps: a observação
# dos processos é feita do lado de fora, pelo host.
FROM python:3.15-slim-trixie

LABEL org.opencontainers.image.title="dr2-at-montecarlo" \
      org.opencontainers.image.description="Aproximação de pi por Monte Carlo, serial e paralela" \
      org.opencontainers.image.authors="André Luis Becker"

# Saída sem buffer, para o docker logs acompanhar a execução, e nada de .pyc na camada gravável.
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

# Usuário comum com o UID do usuário do host: os logs gravados no volume ficam com o dono certo.
ARG UID=1000
RUN useradd --uid "${UID}" --no-create-home --shell /usr/sbin/nologin aluno \
 && install -d -o aluno -g aluno /app /app/logs

WORKDIR /app
COPY --chown=aluno:aluno src/monte_carlo_pi.py src/experimentos.py ./
USER aluno

# O ENTRYPOINT fixa o programa e o modo paralelo. O CMD traz os parâmetros padrão, e os argumentos do docker run o
# substituem inteiro. Como o argparse fica com a última ocorrência, --modo comparar no docker run continua valendo.
ENTRYPOINT ["python3", "monte_carlo_pi.py", "--modo", "paralelo"]
CMD ["--samples", "20000000"]
