from app.main import app


def test_health_reports_version(monkeypatch):
    monkeypatch.setenv("APP_VERSION", "9.9.9")
    assert app.test_client().get("/health").get_json()["version"] == "9.9.9"


def test_transfer_over_limit_is_refused():
    r = app.test_client().post("/transfers/check", json={"amount_cents": 600_000})
    assert r.status_code == 200 and r.get_json()["allowed"] is False


def test_bad_input_returns_400():
    assert app.test_client().post("/transfers/check", json={}).status_code == 400
