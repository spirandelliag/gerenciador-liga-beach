"""Excecoes de negocio do sistema Liga Beach Tennis."""


class NegocioException(Exception):
    """Excecao base para regras de negocio violadas."""

    def __init__(self, mensagem, codigo=None):
        super().__init__(mensagem)
        self.mensagem = mensagem
        self.codigo = codigo


class CampeonatoNaoEncontrado(NegocioException):
    pass


class JogadorNaoEncontrado(NegocioException):
    pass


class InscricaoNaoEncontrada(NegocioException):
    pass


class PartidaNaoEncontrada(NegocioException):
    pass


class ResultadoInvalido(NegocioException):
    pass


class ClassificacaoIndisponivel(NegocioException):
    pass


class EtapaInvalida(NegocioException):
    pass


class DuplicadoException(NegocioException):
    pass
