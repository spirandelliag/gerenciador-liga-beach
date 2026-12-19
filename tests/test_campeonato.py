"""Testes de gerenciamento de campeonatos."""

from backend.services.campeonato_service import CampeonatoService
from backend.services.exceptions import NegocioException


def test_criar_campeonato_valido(app):
    with app.app_context():
        c = CampeonatoService.criar_campeonato(
            nome="Campeonato de Verao", data="2026-01-15", local="Quadra Central"
        )
        assert c.id is not None
        assert c.nome == "Campeonato de Verao"
        assert c.status == "preparacao"


def test_criar_campeonato_sem_nome(app):
    with app.app_context():
        try:
            CampeonatoService.criar_campeonato(nome="")
            assert False, "Deveria lancar excecao"
        except NegocioException as e:
            assert e.codigo == "nome_obrigatorio"


def test_listar_campeonatos(app):
    with app.app_context():
        CampeonatoService.criar_campeonato(nome="Campeonato A")
        CampeonatoService.criar_campeonato(nome="Campeonato B")
        campeonatos = CampeonatoService.listar_campeonatos()
        assert len(campeonatos) == 2


def test_alterar_status(app):
    with app.app_context():
        c = CampeonatoService.criar_campeonato(nome="Campeonato X")
        CampeonatoService.alterar_status(c.id, "inscricoes_abertas")
        atualizado = CampeonatoService.buscar_campeonato(c.id)
        assert atualizado.status == "inscricoes_abertas"
