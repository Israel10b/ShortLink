from fastapi.testclient import TestClient
from api import app
import database

client = TestClient(app)


def test_status_endpoint():
    response = client.get("/status")

    assert response.status_code == 200
    assert response.json() == {"status": "running"}

def test_hello_endpoint():
    response = client.get("/hello/John")

    assert response.status_code == 200
    assert response.json() == {"message": "Hello John"}

def test_create_link(tmp_path, monkeypatch):
    monkeypatch.setattr(
        database,
        "DB_PATH",
        tmp_path / "shortlink_test.db"
    )

    database.initialize_database()

    response = client.post(
        "/links",
        json={"url": "https://example.com"})

    assert response.status_code == 200
    data = response.json()

    assert "short_code" in data



def test_create_and_get_link(tmp_path, monkeypatch):
    monkeypatch.setattr(
        database,
        "DB_PATH",
        tmp_path / "shortlink_test.db"
    )

    database.initialize_database()

    create_response = client.post(
        "/links",
        json={"url": "https://example.com"}
    )

    code = create_response.json()["short_code"]
    assert database.get_link(code) == "https://example.com/"

    response = client.get(f"/links/{code}")

    assert response.status_code == 200

    assert response.json() == {"url": "https://example.com/"}



def test_link_not_found(tmp_path, monkeypatch):
    monkeypatch.setattr(
        database,
        "DB_PATH",
        tmp_path / "shortlink_test.db"
    )

    database.initialize_database()

    response = client.get("/links/doesnotexist")

    assert response.status_code == 404

    assert response.json() == {"detail": "Link not found"}


def test_redirect_link(tmp_path, monkeypatch):
    monkeypatch.setattr(
        database,
        "DB_PATH",
        tmp_path / "shortlink_test.db"
    )

    database.initialize_database()

    create_response = client.post(
        "/links",
        json={"url": "https://example.com/"}
    )

    code = create_response.json()["short_code"]

    response = client.get(
        f"/r/{code}",
        follow_redirects=False
    )

    assert response.status_code == 307

    assert response.headers["location"] == "https://example.com/"



def test_invalid_url():
    response = client.post(
        "/links",
        json={"url": "not-a-valid-url"}
    )

    assert response.status_code == 422



def test_missing_url():
    response = client.post(
        "/links",
        json={}
    )

    assert response.status_code == 422


def test_empty_url():
    response = client.post(
        "/links",
        json={"url": ""}
    )

    assert response.status_code == 422



def test_unsupported_scheme():
    response = client.post(
        "/links",
        json={"url": "ftp://example.com"}
    )

    assert response.status_code == 422
