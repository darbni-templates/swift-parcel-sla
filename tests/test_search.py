from tests.conftest import STAFF


def test_search_by_name(client):
    found = client.get("/api/jobs/search?q=Reem", headers=STAFF).get_json()
    assert found["count"] == 1
    assert found["jobs"][0]["tracking_no"] == "SP100009"


def test_search_by_status(client):
    found = client.get("/api/jobs/search?status=out_for_delivery", headers=STAFF).get_json()
    assert [job["tracking_no"] for job in found["jobs"]] == ["SP100010", "SP100013"]


def test_sort_by_created(client):
    found = client.get("/api/jobs/search?q=SP10001&sort=created", headers=STAFF).get_json()
    assert [job["tracking_no"] for job in found["jobs"]] == [
        "SP100011", "SP100014", "SP100010", "SP100013", "SP100012"
    ]
