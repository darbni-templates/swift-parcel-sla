from tests.conftest import STAFF


def test_a_delivered_job_faxes_its_shop(client, new_job):
    no = new_job(fax_number="17004455")["tracking_no"]
    client.post(f"/api/jobs/{no}/assign", json={"driver": 1}, headers=STAFF)
    client.post(f"/api/jobs/{no}/status", json={"status": "delivered"}, headers=STAFF)
    page = client.get(f"/jobs/{no}").get_data(as_text=True)
    assert "Fax confirmation: sent to 17004455 on 24 Nov 2026, 09:00" in page


def test_no_fax_number_no_fax(client):
    assert "Fax confirmation: none" in client.get("/jobs/SP100001").get_data(as_text=True)
