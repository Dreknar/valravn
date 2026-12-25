# syntax=docker/dockerfile:1
ARG PYTHON_VERSION=3.13
FROM python:${PYTHON_VERSION}-slim AS builder

ENV APP_HOME=/opt/raven \
    WORKERS=4
WORKDIR $APP_HOME
COPY --chown=1000:1000 pyproject.toml ./
RUN pip install --no-cache-dir "uvicorn==0.34" \
    && rm -rf /root/.cache

FROM python:3.13-slim
COPY --from=builder /opt/raven /opt/raven
EXPOSE 8080
USER raven
HEALTHCHECK --interval=30s CMD curl -f http://localhost:8080/health
ENTRYPOINT ["python", "-m", "raven"]
