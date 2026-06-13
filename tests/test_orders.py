from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "UP",
        "service": "order-service"
    }


def test_create_order():
    response = client.post(
        "/orders",
        json={
            "customer_id": 101,
            "total_amount": 159998.0,
            "status": "PLACED"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["customer_id"] == 101
    assert data["total_amount"] == 159998.0
    assert data["status"] == "PLACED"
    assert "id" in data


def test_get_orders():
    response = client.get("/orders/101")

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list)
    assert len(data) > 0

    assert data[0]["customer_id"] == 101