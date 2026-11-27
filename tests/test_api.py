from tests.conftest import DANA, GULF, STAFF


def test_a_shop_creates_a_job(new_job):
    job = new_job()
    assert job["tracking_no"] == "SP100015"
    assert job["client"] == "Gulf Gadgets"
    assert job["status"] == "created"
    assert job["hub"] == "Manama Central"
    assert job["km"] == 0.6
    assert job["created_at"] == "2026-11-24 06:00"  # 09:00 in Bahrain, saved in UTC


def test_a_tuesday_job_is_due_a_day_later(new_job):
    assert new_job()["due_at"] == "2026-11-25 06:00"


def test_missing_details_are_refused(client):
    response = client.post("/api/jobs", json={"consignee": "Sara Ahmed"}, headers=GULF)
    assert response.status_code == 400
    assert response.get_json() == {"error": "missing or wrong details"}


def test_an_unknown_key_is_refused(client):
    response = client.get("/api/jobs/SP100001", headers={"X-Api-Key": "nope"})
    assert response.status_code == 401


def test_a_shop_reads_its_job(client):
    response = client.get("/api/jobs/SP100002", headers=DANA)
    assert response.status_code == 200
    assert response.get_json()["consignee"] == "Ali Redha"


def test_a_job_goes_out_and_is_delivered(client, new_job):
    no = new_job()["tracking_no"]
    assert client.post(f"/api/jobs/{no}/status", json={"status": "picked_up"}, headers=STAFF).status_code == 200
    refused = client.post(f"/api/jobs/{no}/status", json={"status": "out_for_delivery"}, headers=STAFF)
    assert refused.status_code == 409
    assigned = client.post(f"/api/jobs/{no}/assign", json={"driver": 2}, headers=STAFF)
    assert assigned.get_json()["driver"] == "Suresh Nair"
    client.post(f"/api/jobs/{no}/status", json={"status": "out_for_delivery"}, headers=STAFF)
    done = client.post(f"/api/jobs/{no}/status", json={"status": "delivered"}, headers=STAFF)
    assert done.get_json()["status"] == "delivered"
    assert done.get_json()["delivered_at"] == "2026-11-24 06:00"


def test_the_nearest_driver_gets_the_job(client, new_job):
    no = new_job()["tracking_no"]  # in Manama: Hamad Isa is the nearest active driver
    response = client.post(f"/api/jobs/{no}/assign", headers=STAFF)
    assert response.get_json()["driver"] == "Hamad Isa"


def test_a_failed_job_needs_a_reason(client):
    response = client.post("/api/jobs/SP100013/status", json={"status": "failed"}, headers=STAFF)
    assert response.status_code == 400


def test_staff_only(client):
    response = client.post("/api/jobs/SP100013/status", json={"status": "delivered"})
    assert response.status_code == 401
