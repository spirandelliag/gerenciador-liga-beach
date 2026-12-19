"""Servico de gerenciamento de inscricoes."""

from ..models import Inscricao, db
from .exceptions import InscricaoNaoEncontrada, NegocioException, DuplicadoException

STATUS_INSCRICAO = ["ativa", "cancelada"]


class InscricaoService:
    @staticmethod
    def inscrever_jogador(campeonato_id, jogador_id):
        existente = Inscricao.query.filter_by(
            campeonato_id=campeonato_id, jogador_id=jogador_id
        ).first()
        if existente:
            raise DuplicadoException(
                "Jogador ja inscrito neste campeonato.",
                codigo="inscricao_duplicada",
            )
        inscricao = Inscricao(
            campeonato_id=campeonato_id,
            jogador_id=jogador_id,
            status="ativa",
        )
        db.session.add(inscricao)
        db.session.commit()
        return inscricao

    @staticmethod
    def listar_inscricoes(campeonato_id, apenas_ativas=True):
        query = Inscricao.query.filter_by(campeonato_id=campeonato_id)
        if apenas_ativas:
            query = query.filter_by(status="ativa")
        return query.order_by(Inscricao.inscrito_em.asc()).all()

    @staticmethod
    def buscar_inscricao(inscricao_id):
        inscricao = db.session.get(Inscricao, inscricao_id)
        if not inscricao:
            raise InscricaoNaoEncontrada(
                "Inscricao nao encontrada.", codigo="inscricao_nao_encontrada"
            )
        return inscricao

    @staticmethod
    def cancelar_inscricao(inscricao_id):
        inscricao = InscricaoService.buscar_inscricao(inscricao_id)
        inscricao.status = "cancelada"
        db.session.commit()
        return inscricao

    @staticmethod
    def encerrar_inscricoes(campeonato_id):
        inscricoes = Inscricao.query.filter_by(
            campeonato_id=campeonato_id, status="ativa"
        ).all()
        for inscricao in inscricoes:
            inscricao.status = "encerrada"
        db.session.commit()
        return inscricoes

    @staticmethod
    def atribuir_grupo(inscricao_id, grupo):
        inscricao = InscricaoService.buscar_inscricao(inscricao_id)
        inscricao.grupo = grupo
        db.session.commit()
        return inscricao
