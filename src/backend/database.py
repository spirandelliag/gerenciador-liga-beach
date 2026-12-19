"""Configuracao do banco de dados e sessao SQLAlchemy."""

from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


def init_db(app):
    """Inicializa a extensao SQLAlchemy com a aplicacao Flask."""
    db.init_app(app)
    return db
