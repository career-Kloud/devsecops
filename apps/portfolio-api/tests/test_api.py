from fastapi.testclient import TestClient
from aegis_api.main import app
from aegis_api.db import Base, engine

client = TestClient(app)

def setup_function():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

def test_health_and_ready():
    assert client.get("/health").json()["status"] == "healthy"
    assert client.get("/ready").status_code == 200

def test_create_and_get_portfolio():
    payload = {"portfolio_id": "P100", "name": "Growth Portfolio", "currency": "GBP"}
    created = client.post("/portfolios", json=payload)
    assert created.status_code == 201
    assert created.json()["portfolio_id"] == "P100"
    fetched = client.get("/portfolios/P100")
    assert fetched.status_code == 200
    assert fetched.json()["currency"] == "GBP"

def test_duplicate_returns_conflict():
    payload = {"portfolio_id": "P200", "name": "Income Portfolio", "currency": "GBP"}
    assert client.post("/portfolios", json=payload).status_code == 201
    assert client.post("/portfolios", json=payload).status_code == 409

def test_reject_invalid_currency():
    payload = {"portfolio_id": "P300", "name": "Invalid Portfolio", "currency": "XXX"}
    assert client.post("/portfolios", json=payload).status_code == 422

def test_missing_portfolio():
    assert client.get("/portfolios/UNKNOWN").status_code == 404
