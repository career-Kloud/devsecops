from behave import given, when, then
from fastapi.testclient import TestClient
from aegis_api.main import app
client = TestClient(app)

@given("the API is available")
def api_available(context):
    assert client.get("/health").status_code == 200

@when('I create portfolio "{portfolio_id}" with currency "{currency}"')
def create_portfolio(context, portfolio_id, currency):
    context.response = client.post("/portfolios", json={
        "portfolio_id": portfolio_id, "name": "BDD Portfolio", "currency": currency
    })

@then("the API returns status {status:d}")
def check_status(context, status):
    assert context.response.status_code == status
