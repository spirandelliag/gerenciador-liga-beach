"""Testes de geracao de partidas classificatorias (rotação de duplas)."""

from backend.services.campeonato_service import CampeonatoService
from backend.services.jogador_service import JogadorService
from backend.services.inscricao_service import InscricaoService
from backend.services.organizacao_service import OrganizacaoService
from backend.services.partida_service import PartidaService


def test_gerar_partidas_grupo_quatro(app):
    """Grupo de 4 gera 3 partidas com rotacao: ABxCD, ACxBD, ADxBC."""
    with app.app_context():
        c = CampeonatoService.criar_campeonato(nome="Campeonato Partidas")
        nomes = ["Ana", "Bruno", "Carlos", "Daniela"]
        ids = []
        for nome in nomes:
            j = JogadorService.cadastrar_jogador(nome=nome)
            ids.append(j.id)
            InscricaoService.inscrever_jogador(c.id, j.id)
        OrganizacaoService.realizar_organizacao(c.id)
        partidas = PartidaService.gerar_partidas_classificatorias(c.id)

        assert len(partidas) == 3

        # Verifica combinacoes de duplas (lado A tem 2 jogadores, lado B tem 2)
        from backend.models import ParticipacaoPartida
        combinacoes = []
        for p in partidas:
            lado_a = [
                i.inscricao.jogador.nome
                for i in ParticipacaoPartida.query.filter_by(partida_id=p.id, lado="A").all()
            ]
            lado_b = [
                i.inscricao.jogador.nome
                for i in ParticipacaoPartida.query.filter_by(partida_id=p.id, lado="B").all()
            ]
            combinacoes.append((sorted(lado_a), sorted(lado_b)))

        esperado = [
            (sorted(["Ana", "Bruno"]), sorted(["Carlos", "Daniela"])),
            (sorted(["Ana", "Carlos"]), sorted(["Bruno", "Daniela"])),
            (sorted(["Ana", "Daniela"]), sorted(["Bruno", "Carlos"])),
        ]
        for par in esperado:
            assert par in combinacoes


def test_nao_gerar_partidas_duplicadas(app):
    with app.app_context():
        c = CampeonatoService.criar_campeonato(nome="Campeonato Duplicado")
        for nome in ["Ana", "Bruno", "Carlos", "Daniela"]:
            j = JogadorService.cadastrar_jogador(nome=nome)
            InscricaoService.inscrever_jogador(c.id, j.id)
        OrganizacaoService.realizar_organizacao(c.id)
        PartidaService.gerar_partidas_classificatorias(c.id)
        try:
            PartidaService.gerar_partidas_classificatorias(c.id)
            assert False, "Deveria lancar excecao de partidas ja geradas"
        except Exception as e:
            assert "ja foram geradas" in str(e)
