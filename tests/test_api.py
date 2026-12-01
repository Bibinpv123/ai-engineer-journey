# tests/test_api.py
from fastapi.testclient import TestClient
from week03.app import app


def token(client: TestClient, cid: str, secret: str) -> dict:
    r = client.post("/token", data={"grant_type": "client_credentials",
                                     "client_id": cid, "client_secret": secret})
    return {"Authorization": f"Bearer {r.json()['access_token']}"}


def test_health():
    with TestClient(app) as c:
        assert c.get("/health").json() == {"status": "ok"}


def test_create_and_read_ticket():
    with TestClient(app) as c:
        h = token(c, "support-bot", "s3cret")
        r = c.post("/tickets", json={"title": "Test", "customer_id": 1}, headers=h)
        assert r.status_code == 201
        assert c.get(f"/tickets/{r.json()['id']}", headers=h).status_code == 200


def test_reporting_cannot_write():
    with TestClient(app) as c:
        h = token(c, "reporting", "r3port")
        assert c.post("/tickets", json={"title": "x", "customer_id": 1}, headers=h).status_code == 403

# run inside Docker:
# docker build --target test -t tickets-test .
# docker run --rm tickets-test
