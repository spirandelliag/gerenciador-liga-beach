"""Testes de eliminatorias (duplas, semifinais, final, campeao)."""

from backend.services.campeonato_service import CampeonatoService
from backend.services.jogador_service import JogadorService
from backend.services.inscricao_service import InscricaoService
from backend.services.organizacao_service import OrganizacaoService
from backend.services.partida_service import PartidaService
from backend.services.resultado_service import ResultadoService
from backend.services.classificacao_service import ClassificacaoService
from backend.services.eliminatoria_service import EliminatoriaService
from backend.models import Etapa, Partida


def test_gerar_quatro_duplas_eliminatorias(app):
    with app.app_context():
        c = CampeonatoService.criar_campeonato(nome="Campeonato Eliminatorias")
        for i in range(16):
            j = JogadorService.cadastrar_jogador(nome=f"Jogador {i+1:02d}")
            InscricaoService.inscrever_jogador(c.id, j.id)
        OrganizacaoService.realizar_organizacao(c.id)
        PartidaService.gerar_partidas_classificatorias(c.id)
        for p in Partida.query.all():
            ResultadoService.registrar_resultado(p.id, 6 + (p.numero % 3), 4 + (p.numero % 2))
        ClassificacaoService.recalcular_classificacao(c.id)

        duplas = EliminatoriaService.gerar_duplas_eliminatorias(c.id)
        assert len(duplas) == 4
        identificacoes = [d["identificacao"] for d in duplas]
        assert identificacoes == ["Dupla 01", "Dupla 02", "Dupla 03", "Dupla 04"]
        for d in duplas:
            assert len(d["integrantes"]) == 2
            ids = [i["inscricao_id"] for i in d["integrantes"]]
            assert len(set(ids)) == 2


def test_gerar_semifinais(app):
    with app.app_context():
        c = CampeonatoService.criar_campeonato(nome="Campeonato Semifinais")
        for i in range(16):
            j = JogadorService.cadastrar_jogador(nome=f"Jogador {i+1:02d}")
            InscricaoService.inscrever_jogador(c.id, j.id)
        OrganizacaoService.realizar_organizacao(c.id)
        PartidaService.gerar_partidas_classificatorias(c.id)
        for p in Partida.query.all():
            ResultadoService.registrar_resultado(p.id, 6 + (p.numero % 3), 4 + (p.numero % 2))
        ClassificacaoService.recalcular_classificacao(c.id)

        EliminatoriaService.gerar_duplas_eliminatorias(c.id)
        semifinais = EliminatoriaService.gerar_semifinais(c.id)
        assert len(semifinais) == 2
        assert semifinais[0]["dupla_a"] == "Dupla 01"
        assert semifinais[0]["dupla_b"] == "Dupla 04"
        assert semifinais[1]["dupla_a"] == "Dupla 02"
        assert semifinais[1]["dupla_b"] == "Dupla 03"


def test_fluxo_eliminatorio_ate_campeao(app):
    """Fluxo completo: duplas -> semifinais -> resultados -> final -> campeao."""
    with app.app_context():
        c = CampeonatoService.criar_campeonato(nome="Campeonato Campeao")
        for i in range(16):
            j = JogadorService.cadastrar_jogador(nome=f"Jogador {i+1:02d}")
            InscricaoService.inscrever_jogador(c.id, j.id)
        OrganizacaoService.realizar_organizacao(c.id)
        PartidaService.gerar_partidas_classificatorias(c.id)
        for p in Partida.query.all():
            ResultadoService.registrar_resultado(p.id, 6 + (p.numero % 3), 4 + (p.numero % 2))
        ClassificacaoService.recalcular_classificacao(c.id)

        EliminatoriaService.gerar_duplas_eliminatorias(c.id)
        semifinais = EliminatoriaService.gerar_semifinais(c.id)

        etapa_sf = Etapa.query.filter_by(campeonato_id=c.id, tipo="semifinal").first()
        partidas_sf = Partida.query.filter_by(etapa_id=etapa_sf.id).all()
        ResultadoService.registrar_resultado(partidas_sf[0].id, 7, 5)
        ResultadoService.registrar_resultado(partidas_sf[1].id, 6, 4)

        final = EliminatoriaService.gerar_final(c.id)
        assert final is not None
        assert len(final["finalista_a"]) == 2
        assert len(final["finalista_b"]) == 2

        etapa_final = Etapa.query.filter_by(campeonato_id=c.id, tipo="final").first()
        partida_final = Partida.query.filter_by(etapa_id=etapa_final.id).first()
        ResultadoService.registrar_resultado(partida_final.id, 8, 6)
        campeao = EliminatoriaService.identificar_campeao(c.id)
        assert campeao is not None
        assert len(campeao["integrantes"]) == 2

        campeonato = CampeonatoService.buscar_campeonato(c.id)
        assert campeonato.status == "finalizado"
