"""Servico de calculo da classificacao individual e identificacao de classificados."""

from ..models import (
    Classificacao,
    Etapa,
    Inscricao,
    ParticipacaoPartida,
    Partida,
    Resultado,
    db,
)
from .exceptions import ClassificacaoIndisponivel, NegocioException
from .campeonato_service import CampeonatoService


class ClassificacaoService:
    @staticmethod
    def recalcular_classificacao(campeonato_id):
        """Recalcula a classificacao individual do zero a partir dos resultados.

        Fonte da verdade: resultados registrados nas partidas classificatorias.
        """
        CampeonatoService.buscar_campeonato(campeonato_id)

        # Remove classificacoes antigas
        Classificacao.query.filter_by(campeonato_id=campeonato_id).delete()
        db.session.flush()

        inscricoes = (
            Inscricao.query.filter_by(campeonato_id=campeonato_id, status="ativa")
            .all()
        )
        if not inscricoes:
            db.session.commit()
            return []

        dados = {
            inscricao.id: {
                "inscricao": inscricao,
                "vitorias": 0,
                "derrotas": 0,
                "pontos_feitos": 0,
                "pontos_sofridos": 0,
            }
            for inscricao in inscricoes
        }

        # Consulta partidas classificatorias com resultado
        etapas = (
            Etapa.query.filter_by(campeonato_id=campeonato_id, tipo="classificatoria")
            .all()
        )
        etapa_ids = [e.id for e in etapas]

        partidas = (
            Partida.query.filter(Partida.etapa_id.in_(etapa_ids))
            .filter(Partida.status == "realizada")
            .all()
        )

        for partida in partidas:
            resultado = Resultado.query.filter_by(partida_id=partida.id).first()
            if not resultado:
                continue

            participacoes = (
                ParticipacaoPartida.query.filter_by(partida_id=partida.id).all()
            )

            lado_a_ids = [
                p.inscricao_id for p in participacoes if p.lado == "A"
            ]
            lado_b_ids = [
                p.inscricao_id for p in participacoes if p.lado == "B"
            ]

            pontos_a = resultado.pontos_lado_a
            pontos_b = resultado.pontos_lado_b
            vencedor = resultado.vencedor_lado

            # Lado A
            for insc_id in lado_a_ids:
                if insc_id not in dados:
                    continue
                dados[insc_id]["pontos_feitos"] += pontos_a
                dados[insc_id]["pontos_sofridos"] += pontos_b
                if vencedor == "A":
                    dados[insc_id]["vitorias"] += 1
                elif vencedor == "B":
                    dados[insc_id]["derrotas"] += 1

            # Lado B
            for insc_id in lado_b_ids:
                if insc_id not in dados:
                    continue
                dados[insc_id]["pontos_feitos"] += pontos_b
                dados[insc_id]["pontos_sofridos"] += pontos_a
                if vencedor == "B":
                    dados[insc_id]["vitorias"] += 1
                elif vencedor == "A":
                    dados[insc_id]["derrotas"] += 1

        # Ordena por vitorias (desc) e saldo (desc)
        ranking = []
        for insc_id, d in dados.items():
            saldo = d["pontos_feitos"] - d["pontos_sofridos"]
            ranking.append(
                {
                    "inscricao_id": insc_id,
                    "vitorias": d["vitorias"],
                    "derrotas": d["derrotas"],
                    "pontos_feitos": d["pontos_feitos"],
                    "pontos_sofridos": d["pontos_sofridos"],
                    "saldo_pontos": saldo,
                    "jogador_nome": d["inscricao"].jogador.nome
                    if d["inscricao"].jogador
                    else None,
                    "grupo": d["inscricao"].grupo,
                }
            )

        ranking.sort(key=lambda x: (x["vitorias"], x["saldo_pontos"]), reverse=True)

        # Persiste classificacao com posicoes
        registros = []
        for posicao, item in enumerate(ranking, start=1):
            registro = Classificacao(
                campeonato_id=campeonato_id,
                inscricao_id=item["inscricao_id"],
                vitorias=item["vitorias"],
                derrotas=item["derrotas"],
                pontos_feitos=item["pontos_feitos"],
                pontos_sofridos=item["pontos_sofridos"],
                saldo_pontos=item["saldo_pontos"],
                posicao=posicao,
            )
            db.session.add(registro)
            registros.append(
                {
                    "posicao": posicao,
                    "inscricao_id": item["inscricao_id"],
                    "jogador_nome": item["jogador_nome"],
                    "grupo": item["grupo"],
                    "vitorias": item["vitorias"],
                    "derrotas": item["derrotas"],
                    "pontos_feitos": item["pontos_feitos"],
                    "pontos_sofridos": item["pontos_sofridos"],
                    "saldo_pontos": item["saldo_pontos"],
                }
            )
        db.session.commit()
        return registros

    @staticmethod
    def consultar_classificacao(campeonato_id):
        registros = (
            Classificacao.query.filter_by(campeonato_id=campeonato_id)
            .order_by(Classificacao.posicao.asc().nullslast(), Classificacao.posicao.asc())
            .all()
        )
        return [r.to_dict() for r in registros]

    @staticmethod
    def identificar_classificados(campeonato_id):
        """Identifica os jogadores que avancam para a fase eliminatoria.

        Regra (4 grupos de 4):
          - 4 primeiros colocados (1o de cada grupo), ordenados por desempenho:
              Dupla 1 = 1o melhor primeiro + 3o melhor primeiro
              Dupla 2 = 2o melhor primeiro + 4o melhor primeiro
          - 2 melhores segundos colocados
          - 2 melhores terceiros colocados
              Dupla 3 = melhor segundo + melhor terceiro
              Dupla 4 = 2o melhor segundo + 2o melhor terceiro
        """
        classificacao = ClassificacaoService.consultar_classificacao(campeonato_id)
        if not classificacao:
            raise ClassificacaoIndisponivel(
                "Classificacao nao disponível. Calcule os resultados primeiro.",
                codigo="classificacao_indisponivel",
            )

        # Agrupa por grupo para determinar 1o, 2o, 3o de cada grupo
        grupos = {}
        for item in classificacao:
            grupos.setdefault(item.get("grupo"), []).append(item)

        # Ordena cada grupo internamente por vitorias/saldo (ja vem ordenado globalmente, mas garante)
        for grupo_nome in grupos:
            grupos[grupo_nome].sort(key=lambda x: (x["vitorias"], x["saldo_pontos"]), reverse=True)

        primeiros = []  # 1o de cada grupo
        segundos = []   # 2o de cada grupo
        terceiros = []  # 3o de cada grupo
        for grupo_nome, itens in grupos.items():
            if len(itens) >= 1:
                primeiros.append(itens[0])
            if len(itens) >= 2:
                segundos.append(itens[1])
            if len(itens) >= 3:
                terceiros.append(itens[2])

        # Ordena os primeiros, segundos e terceiros pelo desempenho geral
        primeiros.sort(key=lambda x: (x["vitorias"], x["saldo_pontos"]), reverse=True)
        segundos.sort(key=lambda x: (x["vitorias"], x["saldo_pontos"]), reverse=True)
        terceiros.sort(key=lambda x: (x["vitorias"], x["saldo_pontos"]), reverse=True)

        classificados = {
            "primeiros": primeiros[:4],
            "segundos": segundos[:2],
            "terceiros": terceiros[:2],
        }
        return classificados
