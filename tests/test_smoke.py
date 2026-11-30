"""Teste simples para validar o funcionamento das fixtures."""


def test_fixtures_funcionam(app, db, client):
    assert app.config["TESTING"] is True
    assert db.engine.url.database == ":memory:"
    assert client.get("/").status_code == 200
