from tests.conftest import STAFF


def test_staff_list_the_clients(client):
    clients = client.get("/api/clients", headers=STAFF).get_json()["clients"]
    assert [c["name"] for c in clients] == ["Gulf Gadgets", "Dana Books", "Pearl Pets", "Oud House"]
    assert clients[0]["api_key"] == "gg-live-4f7d2a9c81e3"


def test_a_new_client_gets_a_working_key(client):
    answer = client.post("/api/clients", json={"name": "Seef Sneakers"}, headers=STAFF)
    assert answer.status_code == 201
    key = answer.get_json()["api_key"]
    job = {"consignee": "Ali Redha", "phone": "36110022", "address": "House 31, Road 4105",
           "area": "Saar", "lat": 26.196, "lon": 50.493, "kg": 2}
    created = client.post("/api/jobs", json=job, headers={"X-Api-Key": key})
    assert created.status_code == 201
    assert created.get_json()["client"] == "Seef Sneakers"
