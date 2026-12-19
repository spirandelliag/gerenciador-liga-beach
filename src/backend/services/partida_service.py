"""Servico de gerenciamento de partidas classificatorias."""

from ..models import Etapa, Inscricao, ParticipacaoPartida, Partida, db
from .exceptions import NegocioException, PartidaNaoEncontrada
from .campeonato_service import CampeonatoService


class PartidaService:
    @staticmethod
    def gerar_partidas_classificatorias(campeonato_id):
        """Gera as partidas da etapa classificatoria com rotacao de duplas.

        Regra Reizinho para grupos de 4: cada jogador forma dupla com cada um
        dos outros exatamente uma vez, resultando em 3 partidas por grupo:
          - Partida 1: A+B contra C+D
          - Partida 2: A+C contra B+D
          - Partida 3: A+D contra B+C
        """
        campeonato = CampeonatoService.buscar_campeonato(campeonato_id)

        etapa = (
            Etapa.query.filter_by(campeonato_id=campeonato_id, tipo="classificatoria")
            .first()
        )
        if not etapa:
            raise NegocioException(
                "Nao existe etapa classificatoria para este campeonato.",
                codigo="etapa_inexistente",
            )

        # Verifica se ja existem partidas geradas para esta etapa
        existentes = Partida.query.filter_by(etapa_id=etapa.id).count()
        if existentes > 0:
            raise NegocioException(
                "As partidas classificatorias ja foram geradas.",
                codigo="partidas_ja_geradas",
            )

        inscricoes = (
            Inscricao.query.filter_by(campeonato_id=campeonato_id, status="ativa")
            .order_by(Inscricao.grupo, Inscricao.jogador_id)
            .all()
        )

        # Agrupa por letra de grupo
        grupos = {}
        for inscricao in inscricoes:
            grupos.setdefault(inscricao.grupo or "Sem grupo", []).append(inscricao)

        partidas_criadas = []
        numero_global = 1

        for grupo_nome in sorted(grupos.keys()):
            membros = grupos[grupo_nome]
            if len(membros) < 2:
                continue  # nao e possível formar partida

            combinacoes = PartidaService._combinacoes_duplas(membros)
            for dupla_a, dupla_b in combinacoes:
                partida = Partida(
                    etapa_id=etapa.id,
                    numero=numero_global,
                    status="pendente",
                )
                db.session.add(partida)
                db.session.flush()  # obtem o id da partida

                for inscricao in dupla_a:
                    db.session.add(
                        ParticipacaoPartida(
                            partida_id=partida.id,
                            inscricao_id=inscricao.id,
                            lado="A",
                        )
                    )
                for inscricao in dupla_b:
                    db.session.add(
                        ParticipacaoPartida(
                            partida_id=partida.id,
                            inscricao_id=inscricao.id,
                            lado="B",
                        )
                    )
                partidas_criadas.append(partida)
                numero_global += 1

        db.session.commit()
        return partidas_criadas

    @staticmethod
    def _combinacoes_duplas(membros):
        """Retorna a lista de (dupla_a, dupla_b) para rotacao de duplas.

        Para 4 membros (A, B, C, D):
          - (A,B) vs (C,D)
          - (A,C) vs (B,D)
          - (A,D) vs (B,C)
        Para quantidades diferentes, forma duplas alternadas o mais equilibrado possivel.
        """
        n = len(membros)
        if n < 2:
            return []

        if n == 4:
            return [
                ([membros[0], membros[1]], [membros[2], membros[3]]),
                ([membros[0], membros[2]], [membros[1], membros[3]]),
                ([membros[0], membros[3]], [membros[1], membros[2]]),
            ]

        # Fallback generico para n != 4: divide em dois lados alternados
        meio = n // 2
        lado_a = membros[:meio]
        lado_b = membros[meio:]
        return [(lado_a, lado_b)]

    @staticmethod
    def listar_partidas(etapa_id):
        return Partida.query.filter_by(etapa_id=etapa_id).order_by(Partida.numero.asc()).all()

    @staticmethod
    def buscar_partida(partida_id):
        partida = db.session.get(Partida, partida_id)
        if not partida:
            raise PartidaNaoEncontrada("Partida nao encontrada.", codigo="partida_nao_encontrada")
        return partida

    @staticmethod
    def detalhar_partida(partida_id):
        partida = PartidaService.buscar_partida(partida_id)
        participacoes = (
            ParticipacaoPartida.query.filter_by(partida_id=partida_id)
            .order_by(ParticipacaoPartida.lado, ParticipacaoPartida.inscricao_id)
            .all()
        )
        lado_a = []
        lado_b = []
        for p in participacoes:
            info = {
                "inscricao_id": p.inscricao_id,
                "jogador_nome": p.inscricao.jogador.nome if p.inscricao and p.inscricao.jogador else None,
            }
            if p.lado == "A":
                lado_a.append(info)
            else:
                lado_b.append(info)
        resultado = partida.resultado
        return {
            "partida": partida.to_dict(),
            "lado_a": lado_a,
            "lado_b": lado_b,
            "resultado": resultado.to_dict() if resultado else None,
            "vencedor_lado": resultado.vencedor_lado if resultado else None,
        }
