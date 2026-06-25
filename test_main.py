from main import app
from fastapi.testclient import TestClient

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200


def test_countries():
    response = client.get("/countries")
    assert response.status_code == 200
    assert sorted(response.json()) == ["England", "France", "Germany", "Italy", "Peru", "Portugal", "Spain"]

def test_cities_for_spain():
    countries_response = client.get("/countries")
    assert countries_response.status_code == 200
    assert "Spain" in countries_response.json()

    response = client.get("/countries/Spain")
    assert response.status_code == 200

    cities = response.json()
    assert isinstance(cities, list)
    assert len(cities) > 0