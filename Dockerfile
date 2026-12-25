FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# server.py не использует внешних зависимостей: только стандартная библиотека Python.
COPY server.py docker-entrypoint.py ./
COPY web/ ./web/

# Непривилегированный пользователь; папка runtime монтируется томом из docker-compose.yml.
RUN useradd --create-home --uid 10001 portal \
    && mkdir -p /app/runtime \
    && chown -R portal:portal /app
USER portal

EXPOSE 8775

ENTRYPOINT ["python", "docker-entrypoint.py"]
