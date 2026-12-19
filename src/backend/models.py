"""Modelagem de dados do sistema Liga Beach Tennis.

Define as entidades e relacionamentos do dominio, seguindo a modelagem
documentada em docs/07-modelagem-de-dados.md.
"""

from datetime import datetime, timezone

from .database import db


def now_utc():
    return datetime.now(timezone.utc)


# ---------- Tabelas auxiliares de relacionamento (nao necessarias no modelo
# atual, mas mantidas para futura expansao) ----------


class Campeonato(db.Model):
    """Representa uma edicao independente da liga."""

    __tablename__ = "campeonato"

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(120), nullable=False)
    descricao = db.Column(db.Text, nullable=True)
    data = db.Column(db.String(20), nullable=True)  # armazenada como texto (YYYY-MM-DD)
    local = db.Column(db.String(120), nullable=True)
    status = db.Column(db.String(40), nullable=False, default="preparacao")
    criado_em = db.Column(db.DateTime, nullable=False, default=now_utc)
    atualizado_em = db.Column(
        db.DateTime, nullable=False, default=now_utc, onupdate=now_utc
    )

    # Relacionamentos
    inscricoes = db.relationship(
        "Inscricao", backref="campeonato", cascade="all, delete-orphan", lazy="dynamic"
    )
    etapas = db.relationship(
        "Etapa", backref="campeonato", cascade="all, delete-orphan", lazy="dynamic"
    )
    duplas_eliminatorias = db.relationship(
        "DuplaEliminatoria",
        backref="campeonato",
        cascade="all, delete-orphan",
        lazy="dynamic",
    )
    classificacoes = db.relationship(
        "Classificacao",
        backref="campeonato",
        cascade="all, delete-orphan",
        lazy="dynamic",
    )

    def to_dict(self):
        return {
            "id": self.id,
            "nome": self.nome,
            "descricao": self.descricao,
            "data": self.data,
            "local": self.local,
            "status": self.status,
            "criado_em": self.criado_em.isoformat() if self.criado_em else None,
            "atualizado_em": self.atualizado_em.isoformat()
            if self.atualizado_em
            else None,
        }


class Jogador(db.Model):
    """Representa uma pessoa cadastrada no sistema."""

    __tablename__ = "jogador"

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(120), nullable=False)
    contato = db.Column(db.String(120), nullable=True)
    criado_em = db.Column(db.DateTime, nullable=False, default=now_utc)
    atualizado_em = db.Column(
        db.DateTime, nullable=False, default=now_utc, onupdate=now_utc
    )

    inscricoes = db.relationship(
        "Inscricao", backref="jogador", cascade="all, delete-orphan", lazy="dynamic"
    )

    def to_dict(self):
        return {
            "id": self.id,
            "nome": self.nome,
            "contato": self.contato,
            "criado_em": self.criado_em.isoformat() if self.criado_em else None,
            "atualizado_em": self.atualizado_em.isoformat()
            if self.atualizado_em
            else None,
        }


class ContaAtleta(db.Model):
    """Acesso individual de um jogador para inscrições e acompanhamento."""

    __tablename__ = "conta_atleta"

    id = db.Column(db.Integer, primary_key=True)
    jogador_id = db.Column(db.Integer, db.ForeignKey("jogador.id"), nullable=False, unique=True)
    email = db.Column(db.String(254), nullable=False, unique=True, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    criado_em = db.Column(db.DateTime, nullable=False, default=now_utc)

    jogador = db.relationship("Jogador", backref=db.backref("conta_atleta", uselist=False))


class Inscricao(db.Model):
    """Participacao de um jogador em um campeonato especifico."""

    __tablename__ = "inscricao"

    id = db.Column(db.Integer, primary_key=True)
    campeonato_id = db.Column(
        db.Integer, db.ForeignKey("campeonato.id"), nullable=False, index=True
    )
    jogador_id = db.Column(
        db.Integer, db.ForeignKey("jogador.id"), nullable=False, index=True
    )
    grupo = db.Column(db.String(10), nullable=True)  # ex: "A", "B", "C", "D"
    status = db.Column(db.String(30), nullable=False, default="ativa")  # ativa, cancelada
    inscrito_em = db.Column(db.DateTime, nullable=False, default=now_utc)

    __table_args__ = (
        db.UniqueConstraint("campeonato_id", "jogador_id", name="uq_inscricao_campeonato_jogador"),
    )

    participacoes = db.relationship(
        "ParticipacaoPartida",
        backref="inscricao",
        cascade="all, delete-orphan",
        lazy="dynamic",
    )
    integrantes_dupla = db.relationship(
        "IntegranteDupla",
        backref="inscricao",
        cascade="all, delete-orphan",
        lazy="dynamic",
    )
    classificacao = db.relationship(
        "Classificacao",
        backref="inscricao",
        uselist=False,
        cascade="all, delete-orphan",
    )

    def to_dict(self):
        return {
            "id": self.id,
            "campeonato_id": self.campeonato_id,
            "jogador_id": self.jogador_id,
            "jogador_nome": self.jogador.nome if self.jogador else None,
            "status": self.status,
            "inscrito_em": self.inscrito_em.isoformat() if self.inscrito_em else None,
        }


class Etapa(db.Model):
    """Fase de um campeonato (classificatoria, semifinal, final)."""

    __tablename__ = "etapa"

    id = db.Column(db.Integer, primary_key=True)
    campeonato_id = db.Column(
        db.Integer, db.ForeignKey("campeonato.id"), nullable=False, index=True
    )
    nome = db.Column(db.String(100), nullable=False)
    tipo = db.Column(db.String(30), nullable=False)  # classificatoria, semifinal, final
    ordem = db.Column(db.Integer, nullable=False, default=0)
    status = db.Column(db.String(30), nullable=False, default="pendente")  # pendente, andamento, concluida

    partidas = db.relationship(
        "Partida", backref="etapa", cascade="all, delete-orphan", lazy="dynamic"
    )

    def to_dict(self):
        return {
            "id": self.id,
            "campeonato_id": self.campeonato_id,
            "nome": self.nome,
            "tipo": self.tipo,
            "ordem": self.ordem,
            "status": self.status,
        }


class Partida(db.Model):
    """Confronto realizado durante o campeonato."""

    __tablename__ = "partida"

    id = db.Column(db.Integer, primary_key=True)
    etapa_id = db.Column(
        db.Integer, db.ForeignKey("etapa.id"), nullable=False, index=True
    )
    numero = db.Column(db.Integer, nullable=False)
    status = db.Column(db.String(30), nullable=False, default="pendente")  # pendente, realizada, cancelada
    realizada_em = db.Column(db.DateTime, nullable=True)

    participacoes = db.relationship(
        "ParticipacaoPartida",
        backref="partida",
        cascade="all, delete-orphan",
        lazy="dynamic",
    )
    resultado = db.relationship(
        "Resultado",
        backref="partida",
        uselist=False,
        cascade="all, delete-orphan",
    )

    def to_dict(self):
        return {
            "id": self.id,
            "etapa_id": self.etapa_id,
            "numero": self.numero,
            "status": self.status,
            "realizada_em": self.realizada_em.isoformat() if self.realizada_em else None,
        }


class ParticipacaoPartida(db.Model):
    """Relaciona um jogador a uma partida e identifica o lado (dupla) a que pertence."""

    __tablename__ = "participacao_partida"

    id = db.Column(db.Integer, primary_key=True)
    partida_id = db.Column(
        db.Integer, db.ForeignKey("partida.id"), nullable=False, index=True
    )
    inscricao_id = db.Column(
        db.Integer, db.ForeignKey("inscricao.id"), nullable=False, index=True
    )
    lado = db.Column(db.String(5), nullable=False)  # A ou B

    __table_args__ = (
        db.UniqueConstraint("partida_id", "inscricao_id", name="uq_participacao_partida_inscricao"),
    )

    def to_dict(self):
        return {
            "id": self.id,
            "partida_id": self.partida_id,
            "inscricao_id": self.inscricao_id,
            "jogador_nome": self.inscricao.jogador.nome if self.inscricao and self.inscricao.jogador else None,
            "lado": self.lado,
        }


class Resultado(db.Model):
    """Pontuacao e resultado de uma partida."""

    __tablename__ = "resultado"

    id = db.Column(db.Integer, primary_key=True)
    partida_id = db.Column(
        db.Integer, db.ForeignKey("partida.id"), nullable=False, index=True, unique=True
    )
    pontos_lado_a = db.Column(db.Integer, nullable=False, default=0)
    pontos_lado_b = db.Column(db.Integer, nullable=False, default=0)
    registrado_em = db.Column(db.DateTime, nullable=False, default=now_utc)
    atualizado_em = db.Column(
        db.DateTime, nullable=False, default=now_utc, onupdate=now_utc
    )

    def to_dict(self):
        return {
            "id": self.id,
            "partida_id": self.partida_id,
            "pontos_lado_a": self.pontos_lado_a,
            "pontos_lado_b": self.pontos_lado_b,
            "registrado_em": self.registrado_em.isoformat() if self.registrado_em else None,
            "atualizado_em": self.atualizado_em.isoformat() if self.atualizado_em else None,
        }

    @property
    def vencedor_lado(self):
        if self.pontos_lado_a > self.pontos_lado_b:
            return "A"
        if self.pontos_lado_b > self.pontos_lado_a:
            return "B"
        return None


class DuplaEliminatoria(db.Model):
    """Dupla formada para a fase eliminatoria."""

    __tablename__ = "dupla_eliminatoria"

    id = db.Column(db.Integer, primary_key=True)
    campeonato_id = db.Column(
        db.Integer, db.ForeignKey("campeonato.id"), nullable=False, index=True
    )
    identificacao = db.Column(db.String(20), nullable=False)  # Dupla 01, Dupla 02...
    status = db.Column(db.String(30), nullable=False, default="ativa")  # ativa, eliminada, campeao

    integrantes = db.relationship(
        "IntegranteDupla",
        backref="dupla",
        cascade="all, delete-orphan",
        lazy="dynamic",
    )

    def to_dict(self):
        return {
            "id": self.id,
            "campeonato_id": self.campeonato_id,
            "identificacao": self.identificacao,
            "status": self.status,
        }


class IntegranteDupla(db.Model):
    """Relaciona um jogador a uma dupla eliminatoria."""

    __tablename__ = "integrante_dupla"

    id = db.Column(db.Integer, primary_key=True)
    dupla_id = db.Column(
        db.Integer, db.ForeignKey("dupla_eliminatoria.id"), nullable=False, index=True
    )
    inscricao_id = db.Column(
        db.Integer, db.ForeignKey("inscricao.id"), nullable=False, index=True
    )

    def to_dict(self):
        return {
            "id": self.id,
            "dupla_id": self.dupla_id,
            "inscricao_id": self.inscricao_id,
            "jogador_nome": self.inscricao.jogador.nome if self.inscricao and self.inscricao.jogador else None,
        }


class Classificacao(db.Model):
    """Dados consolidados da classificacao individual."""

    __tablename__ = "classificacao"

    id = db.Column(db.Integer, primary_key=True)
    campeonato_id = db.Column(
        db.Integer, db.ForeignKey("campeonato.id"), nullable=False, index=True
    )
    inscricao_id = db.Column(
        db.Integer, db.ForeignKey("inscricao.id"), nullable=False, index=True, unique=True
    )
    vitorias = db.Column(db.Integer, nullable=False, default=0)
    derrotas = db.Column(db.Integer, nullable=False, default=0)
    pontos_feitos = db.Column(db.Integer, nullable=False, default=0)
    pontos_sofridos = db.Column(db.Integer, nullable=False, default=0)
    saldo_pontos = db.Column(db.Integer, nullable=False, default=0)
    posicao = db.Column(db.Integer, nullable=True)
    calculado_em = db.Column(db.DateTime, nullable=False, default=now_utc)

    def to_dict(self):
        inscricao = self.inscricao
        return {
            "id": self.id,
            "campeonato_id": self.campeonato_id,
            "inscricao_id": self.inscricao_id,
            "jogador_nome": inscricao.jogador.nome if inscricao and inscricao.jogador else None,
            "grupo": inscricao.grupo if inscricao else None,
            "vitorias": self.vitorias,
            "derrotas": self.derrotas,
            "pontos_feitos": self.pontos_feitos,
            "pontos_sofridos": self.pontos_sofridos,
            "saldo_pontos": self.saldo_pontos,
            "posicao": self.posicao,
            "calculado_em": self.calculado_em.isoformat() if self.calculado_em else None,
        }


class Admin(db.Model):
    """Usuario administrador do sistema."""

    __tablename__ = "admin"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    criado_em = db.Column(db.DateTime, nullable=False, default=now_utc)
    atualizado_em = db.Column(
        db.DateTime, nullable=False, default=now_utc, onupdate=now_utc
    )

    def to_dict(self):
        return {
            "id": self.id,
            "username": self.username,
        }
