FROM python:3.12-slim AS runtime
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
RUN addgroup --system app && adduser --system --ingroup app app
COPY pyproject.toml /app/pyproject.toml
COPY apps/portfolio-api/src /app/src
RUN pip install --no-cache-dir fastapi uvicorn sqlalchemy pydantic \
    opentelemetry-api opentelemetry-sdk \
    opentelemetry-exporter-otlp-proto-grpc \
    opentelemetry-instrumentation-fastapi
RUN chown -R app:app /app
USER app
ENV PYTHONPATH=/app/src
EXPOSE 8000
CMD ["uvicorn", "aegis_api.main:app", "--host", "0.0.0.0", "--port", "8000"]
