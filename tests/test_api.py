"""Testes das rotas de API JSON."""

import json


def test_api_listar_campeonatos(client):
    resp = client.get("/api/campeonatos")
    assert resp.status_code == 200
    dados = json.loads(resp.data)
    assert isinstance(dados, list)


def test_api_login_admin_sucesso(client):
    resp = client.post("/api/admin/login", json={"username": "admin", "senha": "admin123"})
    assert resp.status_code == 200
    dados = json.loads(resp.data)
    assert dados["sucesso"] is True


def test_api_login_admin_falha(client):
    resp = client.post("/api/admin/login", json={"username": "admin", "senha": "senha_errada"})
    assert resp.status_code == 401
