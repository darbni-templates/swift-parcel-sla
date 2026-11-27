def test_the_home_page(client):
    assert b"Swift Parcel operations" in client.get("/").data


def test_a_job_page(client):
    page = client.get("/jobs/SP100002").get_data(as_text=True)
    assert "Job SP100002" in page
    assert "Consignee: Ali Redha" in page
    assert "Due: 16 Nov 2026, 11:30" in page  # Bahrain time
    assert "Late: yes" in page


def test_a_label(client):
    page = client.get("/jobs/SP100005/label").get_data(as_text=True)
    assert "SP100005" in page and "Mohamed Janahi" in page


def test_the_dispatcher_list(client):
    page = client.get("/dispatcher").get_data(as_text=True)
    assert "Open jobs: 4" in page
    assert "SP100012" in page and "Not assigned" in page
    assert "SP100001" not in page  # delivered
