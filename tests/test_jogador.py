"""Testes de gerenciamento de jogadores."""

from backend.services.jogador_service import JogadorService
from backend.services.exceptions import NegocioException


def test_cadastrar_jogador(app):
    with app.app_context():
        j = JogadorService.cadastrar_jogador(nome="Ana Silva", contato="ana@email.com")
        assert j.id is not None
        assert j.nome == "Ana Silva"


def test_cadastrar_jogador_sem_nome(app):
    with app.app_context():
        try:
            JogadorService.cadastrar_jogador(nome="")
            assert False, "Deveria lancar excecao"
        except NegocioException as e:
            assert e.codigo == "nome_obrigatorio"


def test_listar_jogadores(app):
    with app.app_context():
        JogadorService.cadastrar_jogador(nome="Jogador A")
        JogadorService.cadastrar_jogador(nome="Jogador B")
        jogadores = JogadorService.listar_jogadores()
        assert len(jogadores) == 2
