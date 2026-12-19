"""Servico de registro e edicao de resultados de partidas."""

from ..models import Partida, Resultado, db
from .exceptions import NegocioException, PartidaNaoEncontrada
from .partida_service import PartidaService
from .classificacao_service import ClassificacaoService


class ResultadoService:
    @staticmethod
    def registrar_resultado(partida_id, pontos_lado_a, pontos_lado_b):
        """Registra o resultado de uma partida e atualiza a classificacao."""
        partida = PartidaService.buscar_partida(partida_id)

        if pontos_lado_a is None or pontos_lado_b is None:
            raise NegocioException("Informe a pontuacao dos dois lados.", codigo="pontos_ausentes")
        try:
            pontos_lado_a = int(pontos_lado_a)
            pontos_lado_b = int(pontos_lado_b)
        except (TypeError, ValueError):
            raise NegocioException("Os valores de pontuacao devem ser numeros inteiros.", codigo="pontos_invalidos")
        if pontos_lado_a < 0 or pontos_lado_b < 0:
            raise NegocioException("A pontuacao nao pode ser negativa.", codigo="pontos_negativos")

        if partida.resultado:
            raise NegocioException(
                "Esta partida ja possui resultado registrado. Use a edicao.",
                codigo="resultado_existente",
            )

        resultado = Resultado(
            partida_id=partida.id,
            pontos_lado_a=pontos_lado_a,
            pontos_lado_b=pontos_lado_b,
        )
        db.session.add(resultado)
        partida.status = "realizada"
        partida.realizada_em = __import__("datetime").datetime.now(__import__("datetime").timezone.utc)
        db.session.commit()

        ClassificacaoService.recalcular_classificacao(partida.etapa.campeonato_id)
        return resultado

    @staticmethod
    def editar_resultado(partida_id, pontos_lado_a, pontos_lado_b):
        """Correcao de resultado registrado anteriormente."""
        partida = PartidaService.buscar_partida(partida_id)

        if not partida.resultado:
            raise NegocioException(
                "Esta partida nao possui resultado para ser corrigido.",
                codigo="resultado_inexistente",
            )

        try:
            pontos_lado_a = int(pontos_lado_a)
            pontos_lado_b = int(pontos_lado_b)
        except (TypeError, ValueError):
            raise NegocioException("Os valores de pontuacao devem ser numeros inteiros.", codigo="pontos_invalidos")
        if pontos_lado_a < 0 or pontos_lado_b < 0:
            raise NegocioException("A pontuacao nao pode ser negativa.", codigo="pontos_negativos")

        resultado = partida.resultado
        resultado.pontos_lado_a = pontos_lado_a
        resultado.pontos_lado_b = pontos_lado_b
        db.session.commit()

        ClassificacaoService.recalcular_classificacao(partida.etapa.campeonato_id)
        return resultado

    @staticmethod
    def buscar_resultado(partida_id):
        partida = PartidaService.buscar_partida(partida_id)
        return partida.resultado
