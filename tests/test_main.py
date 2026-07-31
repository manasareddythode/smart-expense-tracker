import pytest
from fastapi.testclient import TestClient
from main import app, expenses_db

client = TestClient(app)

@pytest.fixture(autouse=True)
def clear_db():
    """Clear in-memory database before each test."""
    expenses_db.clear()

def test_create_expense():
    payload = {
        "title": "Groceries",
        "amount": 45.50,
        "category": "Food",
        "date": "2026-03-01"
    }
    response = client.post("/expenses", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Groceries"
    assert data["amount"] == 45.50
    assert data["category"] == "Food"
    assert "id" in data

def test_create_expense_invalid_amount():
    payload = {
        "title": "Negative Expense",
        "amount": -10.0,
        "category": "Food",
        "date": "2026-03-01"
    }
    response = client.post("/expenses", json=payload)
    assert response.status_code == 422  # Validation Error

def test_get_expenses_and_filtering():
    # Insert dummy data
    client.post("/expenses", json={"title": "Lunch", "amount": 15.0, "category": "Food", "date": "2026-03-01"})
    client.post("/expenses", json={"title": "Taxi", "amount": 25.0, "category": "Travel", "date": "2026-03-02"})

    # Get all
    res_all = client.get("/expenses")
    assert res_all.status_code == 200
    assert len(res_all.json()) == 2

    # Filter by category
    res_food = client.get("/expenses?category=Food")
    assert res_food.status_code == 200
    assert len(res_food.json()) == 1
    assert res_food.json()[0]["title"] == "Lunch"

def test_expense_summary():
    client.post("/expenses", json={"title": "Coffee", "amount": 5.0, "category": "Food", "date": "2026-03-01"})
    client.post("/expenses", json={"title": "Dinner", "amount": 35.0, "category": "Food", "date": "2026-03-01"})
    client.post("/expenses", json={"title": "Bus", "amount": 10.0, "category": "Travel", "date": "2026-03-02"})

    res = client.get("/expenses/summary")
    assert res.status_code == 200
    data = res.json()
    assert data["total_amount"] == 50.0
    assert data["total_count"] == 3
    assert data["by_category"]["Food"] == 40.0
    assert data["by_category"]["Travel"] == 10.0

def test_delete_expense():
    create_res = client.post("/expenses", json={"title": "Snack", "amount": 3.5, "category": "Food", "date": "2026-03-01"})
    expense_id = create_res.json()["id"]

    # Delete existing
    del_res = client.delete(f"/expenses/{expense_id}")
    assert del_res.status_code == 204

    # Verify deletion
    get_res = client.get("/expenses")
    assert len(get_res.json()) == 0

    # Delete non-existent
    not_found_res = client.delete(f"/expenses/{expense_id}")
    assert not_found_res.status_code == 404