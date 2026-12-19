"""Testes de calculo de classificacao individual (Reizinho)."""

from backend.services.campeonato_service import CampeonatoService
from backend.services.jogador_service import JogadorService
from backend.services.inscricao_service import InscricaoService
from backend.services.organizacao_service import OrganizacaoService
from backend.services.partida_service import PartidaService
from backend.services.resultado_service import ResultadoService
from backend.services.classificacao_service import ClassificacaoService
from backend.models import ParticipacaoPartida


def test_tres_partidas_por_jogador(app):
    """Cada jogador de um grupo de 4 deve disputar exatamente 3 partidas."""
    with app.app_context():
        c = CampeonatoService.criar_campeonato(nome="Campeonato Classificacao")
        jogadores = []
        for nome in ["Ana", "Bruno", "Carlos", "Daniela"]:
            j = JogadorService.cadastrar_jogador(nome=nome)
            jogadores.append(j)
            InscricaoService.inscrever_jogador(c.id, j.id)
        OrganizacaoService.realizar_organizacao(c.id)
        PartidaService.gerar_partidas_classificatorias(c.id)

        for j in jogadores:
            inscricoes = [i for i in InscricaoService.listar_inscricoes(c.id) if i.jogador_id == j.id]
            participacoes = ParticipacaoPartida.query.filter_by(inscricao_id=inscricoes[0].id).all()
            assert len(participacoes) == 3


def test_vitorias_e_saldo(app):
    """Verifica vitorias e saldo de pontos apos registrar resultados."""
    with app.app_context():
        c = CampeonatoService.criar_campeonato(nome="Campeonato Classificacao")
        jogadores = {}
        for nome in ["Ana", "Bruno", "Carlos", "Daniela"]:
            j = JogadorService.cadastrar_jogador(nome=nome)
            jogadores[nome] = j
            InscricaoService.inscrever_jogador(c.id, j.id)
        OrganizacaoService.realizar_organizacao(c.id)
        PartidaService.gerar_partidas_classificatorias(c.id)

        from backend.models import Partida
        partidas = Partida.query.order_by(Partida.numero.asc()).all()
        # Partida 1: Ana+Bruno (6) vs Carlos+Daniela (4) -> lado A vence
        ResultadoService.registrar_resultado(partidas[0].id, 6, 4)
        # Partida 2: Ana+Carlos (5) vs Bruno+Daniela (7) -> lado B vence
        ResultadoService.registrar_resultado(partidas[1].id, 5, 7)
        # Partida 3: Ana+Daniela (8) vs Bruno+Carlos (3) -> lado A vence
        ResultadoService.registrar_resultado(partidas[2].id, 8, 3)

        classificacao = ClassificacaoService.recalcular_classificacao(c.id)
        assert len(classificacao) == 4

        ana = [x for x in classificacao if x["jogador_nome"] == "Ana"][0]
        assert ana["vitorias"] == 2
        assert ana["saldo_pontos"] == (6 - 4) + (5 - 7) + (8 - 3)  # 5

        bruno = [x for x in classificacao if x["jogador_nome"] == "Bruno"][0]
        assert bruno["vitorias"] == 2

        carlos = [x for x in classificacao if x["jogador_nome"] == "Carlos"][0]
        assert carlos["vitorias"] == 0

        daniela = [x for x in classificacao if x["jogador_nome"] == "Daniela"][0]
        assert daniela["vitorias"] == 2

        # Ordenacao: vitorias desc, saldo desc
        vitorias = [x["vitorias"] for x in classificacao]
        assert vitorias == sorted(vitorias, reverse=True)


def test_edicao_resultado_recalcula_classificacao(app):
    """Corrigir um resultado deve atualizar a classificacao."""
    with app.app_context():
        c = CampeonatoService.criar_campeonato(nome="Campeonato Edicao")
        jogadores = {}
        for nome in ["Ana", "Bruno", "Carlos", "Daniela"]:
            j = JogadorService.cadastrar_jogador(nome=nome)
            jogadores[nome] = j
            InscricaoService.inscrever_jogador(c.id, j.id)
        OrganizacaoService.realizar_organizacao(c.id)
        PartidaService.gerar_partidas_classificatorias(c.id)

        from backend.models import Partida
        partidas = Partida.query.all()
        ResultadoService.registrar_resultado(partidas[0].id, 6, 4)
        antes = ClassificacaoService.consultar_classificacao(c.id)

        ResultadoService.editar_resultado(partidas[0].id, 6, 0)
        depois = ClassificacaoService.consultar_classificacao(c.id)

        ana_antes = [x for x in antes if x["jogador_nome"] == "Ana"][0]
        ana_depois = [x for x in depois if x["jogador_nome"] == "Ana"][0]
        assert ana_depois["saldo_pontos"] != ana_antes["saldo_pontos"]
