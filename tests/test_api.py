
from datetime import date, timedelta

from fastapi.testclient import TestClient

from api.main import app


client = TestClient(app)


def test_root():

    response = client.get("/")

    assert response.status_code == 200

    print("Root endpoint passed")


def test_health():

    response = client.get("/health")

    assert response.status_code == 200

    assert response.json()["status"] == "healthy"

    print("Health endpoint passed")


def test_invalid_request():

    start = date.today() + timedelta(days=1)
    end = start + timedelta(days=3)

    response = client.post(
        "/plan-trip",
        json={
            "origin": "Chennai",
            "destination": "Ooty",
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "transport": "car",
            "travellers": [{"age": 22}],
            "budget": -5000
        }
    )

    assert response.status_code == 422

    print("Input validation passed")


if __name__ == "__main__":

    test_root()
    test_health()
    test_invalid_request()

    print("\nAll API tests passed!")
