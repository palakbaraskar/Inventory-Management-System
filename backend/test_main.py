import os

os.environ["DATABASE_URL"] = "sqlite:///./test.db"

import pytest
from fastapi.testclient import TestClient

import database_model
from main import app
from session import engine

client = TestClient(app)


@pytest.fixture(autouse=True)
def clean_db():
    """Start every test with empty tables."""
    database_model.Base.metadata.drop_all(bind=engine)
    database_model.Base.metadata.create_all(bind=engine)
    yield


def make_product(**overrides):
    data = {
        "name": "Keyboard",
        "description": "Electronics",
        "price": 49.99,
        "quantity": 20,
    }
    data.update(overrides)
    return data


def test_root_returns_welcome_message():
    response = client.get("/")
    assert response.status_code == 200
    assert "welcome" in response.json()["message"].lower()


def test_get_all_products_empty():
    response = client.get("/products")
    assert response.status_code == 200
    assert response.json() == []


def test_add_product():
    response = client.post("/products", json=make_product())
    assert response.status_code == 200
    body = response.json()
    assert body["id"] is not None
    assert body["name"] == "Keyboard"
    assert body["quantity"] == 20


def test_get_product_by_id():
    created = client.post("/products", json=make_product()).json()
    response = client.get(f"/products/{created['id']}")
    assert response.status_code == 200
    assert response.json()["name"] == "Keyboard"


def test_get_missing_product_returns_404():
    response = client.get("/products/9999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Product not found"


def test_update_product():
    created = client.post("/products", json=make_product()).json()
    updated = make_product(name="Mechanical Keyboard", price=89.5, quantity=5)
    response = client.put(f"/products/{created['id']}", json=updated)
    assert response.status_code == 200
    assert response.json()["name"] == "Mechanical Keyboard"
    assert response.json()["quantity"] == 5


def test_update_missing_product_returns_404():
    response = client.put("/products/9999", json=make_product())
    assert response.status_code == 404


def test_delete_product():
    created = client.post("/products", json=make_product()).json()
    response = client.delete(f"/products/{created['id']}")
    assert response.status_code == 200
    assert client.get(f"/products/{created['id']}").status_code == 404


def test_delete_missing_product_returns_404():
    response = client.delete("/products/9999")
    assert response.status_code == 404


def test_invalid_product_is_rejected():
    # price must be a number -> Pydantic validation should return 422
    bad = make_product(price="not-a-number")
    response = client.post("/products", json=bad)
    assert response.status_code == 422


def test_missing_field_is_rejected():
    bad = make_product()
    del bad["name"]
    response = client.post("/products", json=bad)
    assert response.status_code == 422