"""Servico de organizacao e sorteio dos participantes."""

import random

from ..models import Etapa, Inscricao, db
from .exceptions import CampeonatoNaoEncontrado, NegocioException
from .campeonato_service import CampeonatoService

TAMANHO_PREFERENCIAL_GRUPO = 4


class OrganizacaoService:
    @staticmethod
    def realizar_organizacao(campeonato_id):
        """Sorteia e distribui os inscritos em grupos equilibrados.

        Preferencialmente grupos de 4 jogadores. Quando a quantidade nao for
        multiplo de 4, distribui o restante nos grupos existentes de forma
        equilibrada (tamanhos diferencam no maximo em 1).
        """
        campeonato = CampeonatoService.buscar_campeonato(campeonato_id)

        inscricoes = (
            Inscricao.query.filter_by(campeonato_id=campeonato_id, status="ativa")
            .all()
        )
        if not inscricoes:
            raise NegocioException(
                "Nao ha inscritos ativos para organizar.",
                codigo="sem_inscritos",
            )

        # Embaralha para sorteio aleatorio
        random.shuffle(inscricoes)

        total = len(inscricoes)
        num_grupos = max(1, (total + TAMANHO_PREFERENCIAL_GRUPO - 1) // TAMANHO_PREFERENCIAL_GRUPO)

        # Distribui os jogadores entre os grupos de forma equilibrada
        grupos = [[] for _ in range(num_grupos)]
        for idx, inscricao in enumerate(inscricoes):
            grupos[idx % num_grupos].append(inscricao)

        # Atribui letra ao grupo (A, B, C, ...) e atualiza as inscricoes
        letras = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        distribuicao = []
        for gi, grupo in enumerate(grupos):
            letra = letras[gi] if gi < len(letras) else f"G{gi + 1}"
            for inscricao in grupo:
                inscricao.grupo = letra
                distribuicao.append(
                    {"grupo": letra, "jogador_id": inscricao.jogador_id, "jogador_nome": inscricao.jogador.nome}
                )
        db.session.commit()

        # Cria a etapa classificatoria se nao existir
        OrganizacaoService._garantir_etapa_classificatoria(campeonato_id)

        return {
            "campeonato_id": campeonato_id,
            "total_participantes": total,
            "numero_grupos": num_grupos,
            "grupos": {
                g["grupo"]: [x for x in distribuicao if x["grupo"] == g["grupo"]]
                for g in distribuicao
            },
        }

    @staticmethod
    def visualizar_grupos(campeonato_id):
        inscricoes = (
            Inscricao.query.filter_by(campeonato_id=campeonato_id, status="ativa")
            .order_by(Inscricao.grupo, Inscricao.jogador_id)
            .all()
        )
        grupos = {}
        for inscricao in inscricoes:
            grupos.setdefault(inscricao.grupo or "Sem grupo", []).append(
                {
                    "inscricao_id": inscricao.id,
                    "jogador_id": inscricao.jogador_id,
                    "jogador_nome": inscricao.jogador.nome,
                }
            )
        return grupos

    @staticmethod
    def ajustar_grupo(inscricao_id, grupo):
        from .inscricao_service import InscricaoService

        return InscricaoService.atribuir_grupo(inscricao_id, grupo)

    @staticmethod
    def _garantir_etapa_classificatoria(campeonato_id):
        from ..models import Etapa

        existe = (
            Etapa.query.filter_by(campeonato_id=campeonato_id, tipo="classificatoria")
            .first()
        )
        if not existe:
            etapa = Etapa(
                campeonato_id=campeonato_id,
                nome="Etapa Classificatoria",
                tipo="classificatoria",
                ordem=1,
                status="pendente",
            )
            db.session.add(etapa)
            db.session.commit()
