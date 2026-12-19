"""Testes de inscricoes."""

from backend.services.campeonato_service import CampeonatoService
from backend.services.jogador_service import JogadorService
from backend.services.inscricao_service import InscricaoService
from backend.services.exceptions import DuplicadoException


def test_inscrever_jogador(app):
    with app.app_context():
        c = CampeonatoService.criar_campeonato(nome="Campeonato Inscricao")
        j = JogadorService.cadastrar_jogador(nome="Jogador Inscricao")
        inscricao = InscricaoService.inscrever_jogador(c.id, j.id)
        assert inscricao.id is not None
        assert inscricao.status == "ativa"


def test_inscricao_duplicada(app):
    with app.app_context():
        c = CampeonatoService.criar_campeonato(nome="Campeonato Dup")
        j = JogadorService.cadastrar_jogador(nome="Jogador Dup")
        InscricaoService.inscrever_jogador(c.id, j.id)
        try:
            InscricaoService.inscrever_jogador(c.id, j.id)
            assert False, "Deveria lancar excecao de duplicado"
        except DuplicadoException as e:
            assert e.codigo == "inscricao_duplicada"
