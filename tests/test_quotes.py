from tests.conftest import STAFF


def test_a_quote(client):
    response = client.get("/api/quote?lat=26.196&lon=50.493&kg=2")  # Saar
    assert response.get_json() == {
        "hub": "Riffa Depot",
        "km": 9.6,
        "price_fils": 2152,
        "price": "2.152 BHD",
    }


def test_a_heavy_parcel_costs_more(client):
    light = client.get("/api/quote?lat=26.196&lon=50.493&kg=10").get_json()
    heavy = client.get("/api/quote?lat=26.196&lon=50.493&kg=10.5").get_json()
    assert heavy["price_fils"] - light["price_fils"] == 500


def test_the_fuel_surcharge(client):
    client.post("/api/rates", json={"fuel_fils_per_km": 35}, headers=STAFF)
    assert client.get("/api/quote?lat=26.196&lon=50.493&kg=2").get_json()["price_fils"] == 2296


def test_a_wrong_quote(client):
    assert client.get("/api/quote?lat=north&lon=50.5&kg=2").status_code == 400
