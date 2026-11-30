"""Teste simples para validar o funcionamento das fixtures."""


def test_fixtures_funcionam(app, db, client):
    assert app.config["TESTING"] is True
    assert db.engine.url.database == ":memory:"
    # Ainda não há rotas registradas (a rota inicial vem em outra issue).
    assert client.get("/").status_code == 404
