import pytest

from ops import create_app

STAFF = {"X-Staff-Key": "dev-staff-key"}
GULF = {"X-Api-Key": "gg-live-4f7d2a9c81e3"}  # the demo shop Gulf Gadgets
DANA = {"X-Api-Key": "db-live-9b2e61c07fa4"}  # the demo shop Dana Books


@pytest.fixture
def app(tmp_path):
    # NOW fixes Swift Parcel's clock (clock.now()): Tuesday 24 November 2026, 09:00 in Bahrain.
    return create_app(
        {"TESTING": True, "DATABASE": str(tmp_path / "test.sqlite"), "NOW": "2026-11-24T09:00"}
    )


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def new_job(client):
    """Create a job for Gulf Gadgets through the API and return its JSON."""

    def create(**changes):
        body = {
            "consignee": "Sara Ahmed",
            "phone": "33445566",
            "address": "Flat 4, Building 12, Road 1702, Block 317",
            "area": "Manama",
            "lat": 26.2285,
            "lon": 50.586,
            "kg": 1.5,
            **changes,
        }
        response = client.post("/api/jobs", json=body, headers=GULF)
        assert response.status_code == 201, response.get_json()
        return response.get_json()

    return create
