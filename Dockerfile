FROM debian:bookworm-slim

RUN apt-get update && apt-get install -y --no-install-recommends \
    python3 \
    cowsay \
    fortune-mod \
    fortunes-min \
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*

ENV PYTHONUNBUFFERED=1

WORKDIR /app

RUN useradd --system --uid 10001 --create-home appuser

COPY server.py /app/server.py

RUN chown -R 10001:10001 /app

USER 10001:10001

EXPOSE 4499

CMD ["python3", "/app/server.py"]
