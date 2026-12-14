import logging
import os
from fastapi import Depends, FastAPI, HTTPException, Response
from sqlalchemy import select, text
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from opentelemetry import trace
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor
from .db import Base, engine, get_db
from .models import PortfolioRecord
from .schemas import PortfolioCreate, PortfolioRead

logging.basicConfig(level=os.getenv("APP_LOG_LEVEL", "INFO"))
logger = logging.getLogger("aegis.portfolio")

if os.getenv("OTEL_ENABLED", "false").lower() == "true":
    resource = Resource.create({
        "service.name": "aegis-portfolio-api",
        "deployment.environment": os.getenv("APP_ENV", "local")
    })
    provider = TracerProvider(resource=resource)
    endpoint = os.getenv("OTEL_EXPORTER_OTLP_ENDPOINT", "http://otel-collector:4317")
    provider.add_span_processor(BatchSpanProcessor(
        OTLPSpanExporter(endpoint=endpoint, insecure=True)
    ))
    trace.set_tracer_provider(provider)

app = FastAPI(title="AEGIS Portfolio API", version="1.0.0")
Base.metadata.create_all(bind=engine)
FastAPIInstrumentor.instrument_app(app)

@app.get("/health")
def health():
    return {"status": "healthy", "service": "aegis-portfolio-api"}

@app.get("/ready")
def readiness(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        return {"status": "ready"}
    except Exception:
        logger.exception("Database readiness check failed")
        raise HTTPException(status_code=503, detail="database unavailable")

@app.post("/portfolios", response_model=PortfolioRead, status_code=201)
def create_portfolio(payload: PortfolioCreate, db: Session = Depends(get_db)):
    record = PortfolioRecord(**payload.model_dump())
    db.add(record)
    try:
        db.commit()
        db.refresh(record)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Portfolio already exists")
    logger.info("portfolio_created", extra={"portfolio_id": record.portfolio_id})
    return record

@app.get("/portfolios", response_model=list[PortfolioRead])
def list_portfolios(db: Session = Depends(get_db)):
    return list(db.scalars(select(PortfolioRecord).order_by(PortfolioRecord.portfolio_id)))

@app.get("/portfolios/{portfolio_id}", response_model=PortfolioRead)
def get_portfolio(portfolio_id: str, db: Session = Depends(get_db)):
    record = db.get(PortfolioRecord, portfolio_id)
    if record is None:
        raise HTTPException(status_code=404, detail="Portfolio not found")
    return record

@app.delete("/portfolios/{portfolio_id}", status_code=204)
def delete_portfolio(portfolio_id: str, db: Session = Depends(get_db)):
    record = db.get(PortfolioRecord, portfolio_id)
    if record is None:
        raise HTTPException(status_code=404, detail="Portfolio not found")
    db.delete(record)
    db.commit()
    return Response(status_code=204)
