FROM ubuntu:24.04

RUN apt-get update && \
    apt-get install -y --no-install-recommends \
    fortune-mod cowsay netcat-openbsd && \
    rm -rf /var/lib/apt/lists/*

ENV PATH="/usr/games:${PATH}"

WORKDIR /app

COPY wisecow.sh .

EXPOSE 4499

CMD ["bash", "./wisecow.sh"]