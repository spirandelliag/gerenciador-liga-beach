"""Fixtures e configuracao para os testes automatizados."""

import os
import sys
import tempfile

raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src_dir = os.path.join(raiz, "src")
sys.path.insert(0, raiz)
sys.path.insert(0, src_dir)

import pytest

from backend.app import create_app
from backend.database import db
from backend.services.auth_service import AuthService


@pytest.fixture
def app():
    """Cria uma aplicacao Flask com banco de dados temporario para testes."""
    db_fd, db_path = tempfile.mkstemp(suffix=".db")
    app = create_app("testing")
    app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{db_path}"
    app.config["TESTING"] = True
    app.config["SECRET_KEY"] = "test-secret-key"

    with app.app_context():
        db.create_all()
        # O create_app ja cria o admin padrao via AuthService.garantir_admin_padrao

    yield app

    os.close(db_fd)
    os.unlink(db_path)


@pytest.fixture
def client(app):
    """Cliente de teste para fazer requisicoes HTTP."""
    return app.test_client()


@pytest.fixture
def admin_client(client):
    """Cliente autenticado como administrador."""
    with client.session_transaction() as sessao:
        sessao["admin_id"] = 1
        sessao["admin_username"] = "admin"
    return client
