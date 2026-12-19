"""Servico de gerenciamento de campeonatos."""

from ..models import Campeonato, db
from .exceptions import CampeonatoNaoEncontrado, NegocioException

STATUS_VALIDOS = [
    "preparacao",
    "inscricoes_abertas",
    "inscricoes_encerradas",
    "organizacao",
    "andamento",
    "finalizado",
]


class CampeonatoService:
    @staticmethod
    def criar_campeonato(nome, descricao=None, data=None, local=None):
        if not nome or not nome.strip():
            raise NegocioException("O nome do campeonato e obrigatorio.", codigo="nome_obrigatorio")
        campeonato = Campeonato(
            nome=nome.strip(),
            descricao=descricao,
            data=data,
            local=local,
            status="preparacao",
        )
        db.session.add(campeonato)
        db.session.commit()
        return campeonato

    @staticmethod
    def listar_campeonatos():
        return Campeonato.query.order_by(Campeonato.criado_em.desc()).all()

    @staticmethod
    def buscar_campeonato(campeonato_id):
        campeonato = db.session.get(Campeonato, campeonato_id)
        if not campeonato:
            raise CampeonatoNaoEncontrado(
                "Campeonato nao encontrado.", codigo="campeonato_nao_encontrado"
            )
        return campeonato

    @staticmethod
    def editar_campeonato(
        campeonato_id,
        nome=None,
        descricao=None,
        data=None,
        local=None,
        status=None,
    ):
        campeonato = CampeonatoService.buscar_campeonato(campeonato_id)
        if nome is not None:
            if not nome.strip():
                raise NegocioException("O nome nao pode ser vazio.", codigo="nome_vazio")
            campeonato.nome = nome.strip()
        if descricao is not None:
            campeonato.descricao = descricao
        if data is not None:
            campeonato.data = data
        if local is not None:
            campeonato.local = local
        if status is not None:
            if status not in STATUS_VALIDOS:
                raise NegocioException(f"Status invalido: {status}", codigo="status_invalido")
            campeonato.status = status
        db.session.commit()
        return campeonato

    @staticmethod
    def alterar_status(campeonato_id, status):
        return CampeonatoService.editar_campeonato(campeonato_id, status=status)

    @staticmethod
    def excluir_campeonato(campeonato_id):
        campeonato = CampeonatoService.buscar_campeonato(campeonato_id)
        from ..models import Etapa, Partida

        tem_partidas = (
            db.session.query(Partida.id)
            .join(Etapa, Etapa.id == Partida.etapa_id)
            .filter(Etapa.campeonato_id == campeonato_id)
            .first()
        )
        if tem_partidas:
            raise NegocioException(
                "Nao e possivel excluir um campeonato que ja possui partidas.",
                codigo="campeonato_com_partidas",
            )
        db.session.delete(campeonato)
        db.session.commit()
