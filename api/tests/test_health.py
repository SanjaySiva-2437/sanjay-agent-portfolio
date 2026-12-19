from fastapi.testclient import TestClient

from app.main import create_app
from app.settings import Settings

SITE = "https://site.example"


def client(**overrides: str) -> TestClient:
    return TestClient(create_app(Settings(_env_file=None, cors_origins=SITE, **overrides)))


def test_health() -> None:
    response = client().get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_only_listed_origins_are_allowed() -> None:
    allowed = client().get("/health", headers={"Origin": SITE})
    other = client().get("/health", headers={"Origin": "https://other.example"})
    assert allowed.headers["access-control-allow-origin"] == SITE
    assert "access-control-allow-origin" not in other.headers


def test_docs_are_hidden_in_production() -> None:
    assert client(app_env="development").get("/docs").status_code == 200
    production = client(app_env="production")
    assert production.get("/docs").status_code == 404
    assert production.get("/openapi.json").status_code == 404


def test_origins_are_normalised() -> None:
    settings = Settings(_env_file=None, cors_origins=" https://a.example/ ,, https://b.example")
    assert settings.cors_origin_list == ["https://a.example", "https://b.example"]
