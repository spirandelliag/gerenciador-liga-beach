"""Servico de autenticacao e autorizacao de administradores."""

from werkzeug.security import check_password_hash, generate_password_hash

from ..models import Admin, ContaAtleta, Jogador, db
from .exceptions import NegocioException


class AuthService:
    @staticmethod
    def autenticar_admin(username, senha):
        admin = Admin.query.filter_by(username=username).first()
        if not admin:
            return None
        if not check_password_hash(admin.password_hash, senha):
            return None
        return admin

    @staticmethod
    def cadastrar_admin_inicial(username, senha):
        if Admin.query.filter_by(username=username).first():
            raise NegocioException("Administrador ja cadastrado.", codigo="admin_existente")
        admin = Admin(
            username=username,
            password_hash=generate_password_hash(senha),
        )
        db.session.add(admin)
        db.session.commit()
        return admin

    @staticmethod
    def garantir_admin_padrao(username="admin", senha="admin123", senha_hash=None):
        """Cria o administrador inicial com senha em texto ou hash fornecido."""
        if not Admin.query.first():
            if senha_hash:
                admin = Admin(username=username, password_hash=senha_hash)
                db.session.add(admin)
                db.session.commit()
            else:
                AuthService.cadastrar_admin_inicial(username, senha)

    @staticmethod
    def listar_admins():
        return Admin.query.order_by(Admin.username.asc()).all()

    @staticmethod
    def cadastrar_atleta(nome, email, senha, contato=None):
        if not nome or not nome.strip():
            raise NegocioException("Informe seu nome.", codigo="nome_obrigatorio")
        email = (email or "").strip().lower()
        if not email or "@" not in email:
            raise NegocioException("Informe um e-mail válido.", codigo="email_invalido")
        if len(senha or "") < 8:
            raise NegocioException("A senha deve ter pelo menos 8 caracteres.", codigo="senha_curta")
        if ContaAtleta.query.filter_by(email=email).first():
            raise NegocioException("Já existe uma conta com este e-mail.", codigo="email_existente")

        jogador = Jogador(nome=nome.strip(), contato=(contato or "").strip() or None)
        db.session.add(jogador)
        db.session.flush()
        conta = ContaAtleta(
            jogador_id=jogador.id,
            email=email,
            password_hash=generate_password_hash(senha),
        )
        db.session.add(conta)
        db.session.commit()
        return conta

    @staticmethod
    def autenticar_atleta(email, senha):
        email = (email or "").strip().lower()
        conta = ContaAtleta.query.filter_by(email=email).first()
        if not conta or not check_password_hash(conta.password_hash, senha or ""):
            return None
        return conta
