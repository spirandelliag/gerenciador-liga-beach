"""Servico de gerenciamento de jogadores."""

from sqlalchemy import exists

from ..models import Jogador, Inscricao, ParticipacaoPartida, db
from .exceptions import JogadorNaoEncontrado, NegocioException


class JogadorService:
    @staticmethod
    def cadastrar_jogador(nome, contato=None):
        if not nome or not nome.strip():
            raise NegocioException("O nome do jogador e obrigatorio.", codigo="nome_obrigatorio")
        jogador = Jogador(nome=nome.strip(), contato=contato)
        db.session.add(jogador)
        db.session.commit()
        return jogador

    @staticmethod
    def listar_jogadores():
        return Jogador.query.order_by(Jogador.nome.asc()).all()

    @staticmethod
    def buscar_jogador(jogador_id):
        jogador = db.session.get(Jogador, jogador_id)
        if not jogador:
            raise JogadorNaoEncontrado("Jogador nao encontrado.", codigo="jogador_nao_encontrado")
        return jogador

    @staticmethod
    def editar_jogador(jogador_id, nome=None, contato=None):
        jogador = JogadorService.buscar_jogador(jogador_id)
        if nome is not None:
            if not nome.strip():
                raise NegocioException("O nome nao pode ser vazio.", codigo="nome_vazio")
            jogador.nome = nome.strip()
        if contato is not None:
            jogador.contato = contato
        db.session.commit()
        return jogador

    @staticmethod
    def remover_jogador(jogador_id):
        jogador = JogadorService.buscar_jogador(jogador_id)
        # Impede remocao se o jogador tiver inscricoes com participacoes em partidas
        tem_participacao = (
            db.session.query(exists().where(ParticipacaoPartida.inscricao_id.in_(
                db.session.query(Inscricao.id).filter(Inscricao.jogador_id == jogador_id)
            )))
            .scalar()
        )
        if tem_participacao:
            raise NegocioException(
                "Nao e possivel remover um jogador que ja participou de partidas.",
                codigo="jogador_com_partidas",
            )
        db.session.delete(jogador)
        db.session.commit()
