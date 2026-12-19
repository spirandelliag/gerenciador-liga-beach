"""Servico de organizacao da fase eliminatoria (duplas, semifinais, final, campeao)."""

from ..models import (
    Classificacao,
    DuplaEliminatoria,
    Etapa,
    IntegranteDupla,
    ParticipacaoPartida,
    Partida,
    Resultado,
    db,
)
from .exceptions import ClassificacaoIndisponivel, NegocioException, PartidaNaoEncontrada
from .campeonato_service import CampeonatoService
from .classificacao_service import ClassificacaoService
from .partida_service import PartidaService


class EliminatoriaService:
    @staticmethod
    def gerar_duplas_eliminatorias(campeonato_id):
        """Gera as quatro duplas eliminatorias a partir da classificacao individual.

        Regra:
          - Dupla 1 = 1o melhor primeiro colocado + 3o melhor primeiro colocado
          - Dupla 2 = 2o melhor primeiro colocado + 4o melhor primeiro colocado
          - Dupla 3 = melhor segundo colocado + melhor terceiro colocado
          - Dupla 4 = 2o melhor segundo colocado + 2o melhor terceiro colocado
        """
        campeonato = CampeonatoService.buscar_campeonato(campeonato_id)
        classificados = ClassificacaoService.identificar_classificados(campeonato_id)

        primeiros = classificados["primeiros"]
        segundos = classificados["segundos"]
        terceiros = classificados["terceiros"]

        if len(primeiros) < 4:
            raise NegocioException(
                "Sao necessarios pelo menos 4 primeiros colocados (um de cada grupo) para formar as duplas.",
                codigo="primeiros_insuficientes",
            )
        if len(segundos) < 2 or len(terceiros) < 2:
            raise NegocioException(
                "Sao necessarios pelo menos 2 segundos e 2 terceiros colocados para formar as duplas.",
                codigo="segundos_terceiros_insuficientes",
            )

        # Remove duplas antigas se existirem
        DuplaEliminatoria.query.filter_by(campeonato_id=campeonato_id).delete()
        db.session.flush()

        combinacoes = [
            ("Dupla 01", [primeiros[0]["inscricao_id"], primeiros[2]["inscricao_id"]]),
            ("Dupla 02", [primeiros[1]["inscricao_id"], primeiros[3]["inscricao_id"]]),
            ("Dupla 03", [segundos[0]["inscricao_id"], terceiros[0]["inscricao_id"]]),
            ("Dupla 04", [segundos[1]["inscricao_id"], terceiros[1]["inscricao_id"]]),
        ]

        duplas = []
        for identificacao, inscricao_ids in combinacoes:
            if len(set(inscricao_ids)) != 2:
                raise NegocioException(
                    "Formacao de dupla invalida: jogador repetido.",
                    codigo="dupla_invalida",
                )
            dupla = DuplaEliminatoria(
                campeonato_id=campeonato_id,
                identificacao=identificacao,
                status="ativa",
            )
            db.session.add(dupla)
            db.session.flush()
            for insc_id in inscricao_ids:
                db.session.add(
                    IntegranteDupla(dupla_id=dupla.id, inscricao_id=insc_id)
                )
            duplas.append(
                {
                    "identificacao": identificacao,
                    "dupla_id": dupla.id,
                    "integrantes": [
                        {
                            "inscricao_id": insc_id,
                            "jogador_nome": InscricaoServiceBuscarJogadorNome(insc_id),
                        }
                        for insc_id in inscricao_ids
                    ],
                }
            )
        db.session.commit()

        # Cria etapa semifinal se nao existir
        EliminatoriaService._garantir_etapa(campeonato_id, "semifinal", 2, "Semifinais")

        return duplas

    @staticmethod
    def gerar_semifinais(campeonato_id):
        """Gera os dois confrontos das semifinais: 1o vs 4o, 2o vs 3o."""
        campeonato = CampeonatoService.buscar_campeonato(campeonato_id)

        duplas = (
            DuplaEliminatoria.query.filter_by(campeonato_id=campeonato_id)
            .order_by(DuplaEliminatoria.identificacao.asc())
            .all()
        )
        if len(duplas) != 4:
            raise NegocioException(
                "Sao necessarias exatamente 4 duplas para gerar as semifinais.",
                codigo="duplas_insuficientes",
            )

        etapa = (
            Etapa.query.filter_by(campeonato_id=campeonato_id, tipo="semifinal")
            .first()
        )
        if not etapa:
            raise NegocioException(
                "Etapa de semifinais nao encontrada.",
                codigo="etapa_semifinal_inexistente",
            )

        existentes = Partida.query.filter_by(etapa_id=etapa.id).count()
        if existentes > 0:
            raise NegocioException(
                "As semifinais ja foram geradas.",
                codigo="semifinais_ja_geradas",
            )

        # Chaveamento: Dupla 1 vs Dupla 4, Dupla 2 vs Dupla 3
        confrontos = [(duplas[0], duplas[3]), (duplas[1], duplas[2])]
        partidas = []
        for idx, (dupla_a, dupla_b) in enumerate(confrontos, start=1):
            partida = Partida(etapa_id=etapa.id, numero=idx, status="pendente")
            db.session.add(partida)
            db.session.flush()

            integrante_a = (
                IntegranteDupla.query.filter_by(dupla_id=dupla_a.id).all()
            )
            integrante_b = (
                IntegranteDupla.query.filter_by(dupla_id=dupla_b.id).all()
            )
            for inte in integrante_a:
                db.session.add(
                    ParticipacaoPartida(
                        partida_id=partida.id,
                        inscricao_id=inte.inscricao_id,
                        lado="A",
                    )
                )
            for inte in integrante_b:
                db.session.add(
                    ParticipacaoPartida(
                        partida_id=partida.id,
                        inscricao_id=inte.inscricao_id,
                        lado="B",
                    )
                )
            partidas.append(
                {
                    "semifinal": f"Semifinal {idx}",
                    "partida_id": partida.id,
                    "dupla_a": dupla_a.identificacao,
                    "dupla_b": dupla_b.identificacao,
                    "integrantes_a": [
                        InscricaoServiceBuscarJogadorNome(i.inscricao_id)
                        for i in integrante_a
                    ],
                    "integrantes_b": [
                        InscricaoServiceBuscarJogadorNome(i.inscricao_id)
                        for i in integrante_b
                    ],
                }
            )
        db.session.commit()
        return partidas

    @staticmethod
    def gerar_final(campeonato_id):
        """Gera a partida final com as vencedoras das duas semifinais."""
        campeonato = CampeonatoService.buscar_campeonato(campeonato_id)

        etapa_sf = Etapa.query.filter_by(
            campeonato_id=campeonato_id, tipo="semifinal"
        ).first()
        if not etapa_sf:
            raise NegocioException(
                "Etapa de semifinais nao encontrada.",
                codigo="etapa_semifinal_inexistente",
            )

        partidas_sf = Partida.query.filter_by(etapa_id=etapa_sf.id).all()
        if len(partidas_sf) != 2:
            raise NegocioException(
                "Sao necessarias duas semifinais para gerar a final.",
                codigo="semifinais_incompletas",
            )
        for p in partidas_sf:
            if not p.resultado:
                raise NegocioException(
                    "Ambas as semifinais devem ter resultado registrado antes da final.",
                    codigo="semifinais_sem_resultado",
                )

        vencedores = []
        for p in partidas_sf:
            lado_vencedor = p.resultado.vencedor_lado
            participacoes = (
                ParticipacaoPartida.query.filter_by(partida_id=p.id).all()
            )
            if lado_vencedor == "A":
                ids_vencedores = [
                    i.inscricao_id for i in participacoes if i.lado == "A"
                ]
            elif lado_vencedor == "B":
                ids_vencedores = [
                    i.inscricao_id for i in participacoes if i.lado == "B"
                ]
            else:
                raise NegocioException(
                    "Resultado de semifinal sem vencedor definido.",
                    codigo="semifinal_sem_vencedor",
                )
            vencedores.append(ids_vencedores)

        etapa_final = (
            Etapa.query.filter_by(campeonato_id=campeonato_id, tipo="final")
            .first()
        )
        if not etapa_final:
            etapa_final = Etapa(
                campeonato_id=campeonato_id,
                nome="Final",
                tipo="final",
                ordem=3,
                status="pendente",
            )
            db.session.add(etapa_final)
            db.session.flush()

        existentes = Partida.query.filter_by(etapa_id=etapa_final.id).count()
        if existentes > 0:
            raise NegocioException(
                "A final ja foi gerada.", codigo="final_ja_gerada"
            )

        partida = Partida(etapa_id=etapa_final.id, numero=1, status="pendente")
        db.session.add(partida)
        db.session.flush()

        for idx, ids in enumerate(vencedores):
            lado = "A" if idx == 0 else "B"
            for insc_id in ids:
                db.session.add(
                    ParticipacaoPartida(
                        partida_id=partida.id,
                        inscricao_id=insc_id,
                        lado=lado,
                    )
                )
        db.session.commit()

        return {
            "partida_id": partida.id,
            "finalista_a": [
                InscricaoServiceBuscarJogadorNome(i) for i in vencedores[0]
            ],
            "finalista_b": [
                InscricaoServiceBuscarJogadorNome(i) for i in vencedores[1]
            ],
        }

    @staticmethod
    def identificar_campeao(campeonato_id):
        """Identifica a dupla campea a partir do resultado da final."""
        campeonato = CampeonatoService.buscar_campeonato(campeonato_id)

        etapa_final = Etapa.query.filter_by(
            campeonato_id=campeonato_id, tipo="final"
        ).first()
        if not etapa_final:
            raise NegocioException(
                "Etapa da final nao encontrada.",
                codigo="etapa_final_inexistente",
            )
        partida = Partida.query.filter_by(etapa_id=etapa_final.id).first()
        if not partida or not partida.resultado:
            raise NegocioException(
                "A final nao possui resultado registrado.",
                codigo="final_sem_resultado",
            )

        lado_vencedor = partida.resultado.vencedor_lado
        participacoes = (
            ParticipacaoPartida.query.filter_by(partida_id=partida.id).all()
        )
        if lado_vencedor == "A":
            ids_campeoes = [i.inscricao_id for i in participacoes if i.lado == "A"]
        elif lado_vencedor == "B":
            ids_campeoes = [i.inscricao_id for i in participacoes if i.lado == "B"]
        else:
            raise NegocioException("Final sem vencedor definido.", codigo="final_sem_vencedor")

        campeao = {
            "dupla": "Final",
            "integrantes": [
                {
                    "inscricao_id": insc_id,
                    "jogador_nome": InscricaoServiceBuscarJogadorNome(insc_id),
                }
                for insc_id in ids_campeoes
            ],
            "resultado": partida.resultado.to_dict(),
        }

        # Marca campeonato como finalizado
        from .campeonato_service import CampeonatoService as CS

        CS.alterar_status(campeonato_id, "finalizado")
        return campeao

    @staticmethod
    def listar_duplas(campeonato_id):
        duplas = (
            DuplaEliminatoria.query.filter_by(campeonato_id=campeonato_id)
            .order_by(DuplaEliminatoria.identificacao.asc())
            .all()
        )
        resultado = []
        for d in duplas:
            integrantes = (
                IntegranteDupla.query.filter_by(dupla_id=d.id).all()
            )
            resultado.append(
                {
                    "id": d.id,
                    "identificacao": d.identificacao,
                    "status": d.status,
                    "integrantes": [
                        {
                            "inscricao_id": i.inscricao_id,
                            "jogador_nome": InscricaoServiceBuscarJogadorNome(
                                i.inscricao_id
                            ),
                        }
                        for i in integrantes
                    ],
                }
            )
        return resultado

    @staticmethod
    def _garantir_etapa(campeonato_id, tipo, ordem, nome):
        existe = (
            Etapa.query.filter_by(campeonato_id=campeonato_id, tipo=tipo).first()
        )
        if not existe:
            etapa = Etapa(
                campeonato_id=campeonato_id,
                nome=nome,
                tipo=tipo,
                ordem=ordem,
                status="pendente",
            )
            db.session.add(etapa)
            db.session.commit()


def InscricaoServiceBuscarJogadorNome(inscricao_id):
    from ..models import Inscricao

    inscricao = db.session.get(Inscricao, inscricao_id)
    if inscricao and inscricao.jogador:
        return inscricao.jogador.nome
    return "Desconhecido"
