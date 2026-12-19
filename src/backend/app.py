"""Aplicacao principal Flask — Liga de Beach Tennis.

Organizacao:
- Rotas web (SSR com Jinja2) para navegador.
- Rotas API JSON em /api/ para operacoes via AJAX.
- Autenticacao de administrador por sessao.
"""

import os

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    session,
    jsonify,
    flash,
)

from .config import config_by_name
from .database import db, init_db
from .models import Campeonato, Etapa, Partida, Resultado, Admin, ContaAtleta, Inscricao, ParticipacaoPartida
from .services import (
    CampeonatoService,
    JogadorService,
    InscricaoService,
    OrganizacaoService,
    PartidaService,
    ResultadoService,
    ClassificacaoService,
    EliminatoriaService,
    AuthService,
)
from .services.exceptions import NegocioException


def create_app(config_name=None):
    if config_name is None:
        config_name = os.getenv("FLASK_ENV", "default")

    app = Flask(
        __name__,
        template_folder=os.path.join(os.path.dirname(__file__), "..", "frontend", "templates"),
        static_folder=os.path.join(os.path.dirname(__file__), "..", "frontend", "static"),
    )
    app.config.from_object(config_by_name.get(config_name, config_by_name["default"]))

    if config_name == "production":
        if not os.getenv("SECRET_KEY"):
            raise RuntimeError("Defina SECRET_KEY antes de iniciar em produção.")
        if not os.getenv("ADMIN_PASSWORD") and not os.getenv("ADMIN_PASSWORD_HASH"):
            raise RuntimeError("Defina ADMIN_PASSWORD ou ADMIN_PASSWORD_HASH antes de iniciar em produção.")

    init_db(app)

    # Garante admin padrao e cria tabelas
    with app.app_context():
        db.create_all()
        AuthService.garantir_admin_padrao(
            app.config.get("ADMIN_USERNAME", "admin"),
            app.config.get("ADMIN_PASSWORD", "admin123"),
            senha_hash=app.config.get("ADMIN_PASSWORD_HASH"),
        )

    # -------------------------- Helpers --------------------------

    def admin_logado():
        return "admin_id" in session

    def destino_local(valor, padrao):
        if valor and valor.startswith("/") and not valor.startswith("//"):
            return valor
        return padrao

    def admin_obrigatorio(f):
        from functools import wraps

        @wraps(f)
        def decorada(*args, **kwargs):
            if not admin_logado():
                if request.path.startswith("/api/"):
                    return jsonify({"erro": "Nao autorizado"}), 401
                flash("Faça login para acessar a area administrativa.", "aviso")
                return redirect(url_for("login"))
            return f(*args, **kwargs)

        return decorada

    def resposta_erro(mensagem, codigo=400):
        if request.path.startswith("/api/") or request.is_json:
            return jsonify({"erro": mensagem}), codigo
        flash(mensagem, "erro")
        return redirect(request.referrer or url_for("index"))

    def resposta_sucesso(mensagem, dados=None, codigo=200):
        if request.path.startswith("/api/") or request.is_json:
            payload = {"sucesso": True, "mensagem": mensagem}
            if dados is not None:
                payload["dados"] = dados
            return jsonify(payload), codigo
        flash(mensagem, "sucesso")
        return redirect(request.referrer or url_for("index"))

    # -------------------------- Autenticacao --------------------------

    @app.route("/login", methods=["GET", "POST"])
    def login():
        if request.method == "POST":
            username = request.form.get("username", "").strip()
            senha = request.form.get("senha", "")
            admin = AuthService.autenticar_admin(username, senha)
            if admin:
                session["admin_id"] = admin.id
                session["admin_username"] = admin.username
                session.permanent = True
                flash("Bem-vindo(a), administrador.", "sucesso")
                return redirect(request.args.get("next") or url_for("admin_dashboard"))
            flash("Identificacao ou senha invalidos.", "erro")
        return render_template("admin_login.html")

    @app.route("/logout")
    def logout():
        session.clear()
        flash("Sessao encerrada.", "sucesso")
        return redirect(url_for("index"))

    @app.route("/atleta/cadastro", methods=["GET", "POST"])
    def atleta_cadastro():
        if request.method == "POST":
            try:
                conta = AuthService.cadastrar_atleta(
                    request.form.get("nome"),
                    request.form.get("email"),
                    request.form.get("senha"),
                    request.form.get("contato"),
                )
                session.clear()
                session["atleta_id"] = conta.id
                session.permanent = True
                flash("Conta criada. Agora você pode acompanhar e se inscrever nos campeonatos.", "sucesso")
                return redirect(destino_local(request.form.get("next"), url_for("area_atleta")))
            except NegocioException as e:
                flash(e.mensagem, "erro")
        return render_template("atleta_cadastro.html", next=request.args.get("next", ""))

    @app.route("/atleta/login", methods=["GET", "POST"])
    def atleta_login():
        if request.method == "POST":
            conta = AuthService.autenticar_atleta(
                request.form.get("email"), request.form.get("senha")
            )
            if conta:
                session.clear()
                session["atleta_id"] = conta.id
                session.permanent = True
                return redirect(destino_local(request.form.get("next"), url_for("area_atleta")))
            flash("E-mail ou senha inválidos.", "erro")
        return render_template("atleta_login.html", next=request.args.get("next", ""))

    @app.route("/atleta/logout", methods=["POST"])
    def atleta_logout():
        session.pop("atleta_id", None)
        flash("Você saiu da sua conta.", "sucesso")
        return redirect(url_for("index"))

    @app.route("/atleta")
    def area_atleta():
        if "atleta_id" not in session:
            return redirect(url_for("atleta_login", next=url_for("area_atleta")))
        conta = db.session.get(ContaAtleta, session["atleta_id"])
        if not conta:
            session.pop("atleta_id", None)
            return redirect(url_for("atleta_login"))

        inscricoes = (
            Inscricao.query.filter_by(jogador_id=conta.jogador_id)
            .order_by(Inscricao.inscrito_em.desc())
            .all()
        )
        campeonatos = []
        for inscricao in inscricoes:
            partidas = (
                ParticipacaoPartida.query.filter_by(inscricao_id=inscricao.id)
                .join(Partida, Partida.id == ParticipacaoPartida.partida_id)
                .order_by(Partida.id.asc())
                .all()
            )
            campeonatos.append({"inscricao": inscricao, "partidas": partidas})
        return render_template("area_atleta.html", conta=conta, campeonatos=campeonatos)

    @app.route("/atleta/campeonato/<int:campeonato_id>/inscrever", methods=["POST"])
    def atleta_inscrever(campeonato_id):
        if "atleta_id" not in session:
            return redirect(url_for("atleta_login", next=url_for("campeonato_detalhe", campeonato_id=campeonato_id)))
        campeonato = CampeonatoService.buscar_campeonato(campeonato_id)
        if campeonato.status != "inscricoes_abertas":
            flash("Este campeonato não está aceitando inscrições no momento.", "erro")
            return redirect(url_for("campeonato_detalhe", campeonato_id=campeonato_id))
        conta = db.session.get(ContaAtleta, session["atleta_id"])
        if not conta:
            session.pop("atleta_id", None)
            return redirect(url_for("atleta_login"))
        try:
            InscricaoService.inscrever_jogador(campeonato_id, conta.jogador_id)
            flash("Inscrição realizada com sucesso.", "sucesso")
        except NegocioException as e:
            flash(e.mensagem, "erro")
        return redirect(url_for("campeonato_detalhe", campeonato_id=campeonato_id))

    # -------------------------- Publico --------------------------

    @app.route("/")
    def index():
        campeonatos = CampeonatoService.listar_campeonatos()
        return render_template("index.html", campeonatos=campeonatos)

    @app.route("/campeonato/<int:campeonato_id>")
    def campeonato_detalhe(campeonato_id):
        campeonato = CampeonatoService.buscar_campeonato(campeonato_id)
        inscricoes = InscricaoService.listar_inscricoes(campeonato_id)
        etapas = Etapa.query.filter_by(campeonato_id=campeonato_id).order_by(Etapa.ordem.asc()).all()
        classificacao = ClassificacaoService.consultar_classificacao(campeonato_id)
        duplas = EliminatoriaService.listar_duplas(campeonato_id)
        atleta_inscrito = False
        if "atleta_id" in session:
            conta_atleta = db.session.get(ContaAtleta, session["atleta_id"])
            if conta_atleta:
                atleta_inscrito = Inscricao.query.filter_by(
                    campeonato_id=campeonato_id,
                    jogador_id=conta_atleta.jogador_id,
                    status="ativa",
                ).first() is not None
        return render_template(
            "campeonato_detalhe.html",
            campeonato=campeonato,
            inscritos=inscricoes,
            etapas=etapas,
            classificacao=classificacao,
            duplas=duplas,
            atleta_inscrito=atleta_inscrito,
            admin=admin_logado(),
        )

    @app.route("/campeonato/<int:campeonato_id>/participantes")
    def campeonato_participantes(campeonato_id):
        campeonato = CampeonatoService.buscar_campeonato(campeonato_id)
        inscricoes = InscricaoService.listar_inscricoes(campeonato_id)
        grupos = OrganizacaoService.visualizar_grupos(campeonato_id)
        return render_template(
            "participantes.html",
            campeonato=campeonato,
            inscricoes=inscricoes,
            grupos=grupos,
            admin=admin_logado(),
        )

    @app.route("/campeonato/<int:campeonato_id>/partidas")
    def campeonato_partidas(campeonato_id):
        campeonato = CampeonatoService.buscar_campeonato(campeonato_id)
        etapas = Etapa.query.filter_by(campeonato_id=campeonato_id).order_by(Etapa.ordem.asc()).all()
        partidas_por_etapa = {}
        for etapa in etapas:
            partidas = Partida.query.filter_by(etapa_id=etapa.id).order_by(Partida.numero.asc()).all()
            partidas_por_etapa[etapa.id] = {
                "etapa": etapa.to_dict(),
                "partidas": [PartidaService.detalhar_partida(p.id) for p in partidas],
            }
        return render_template(
            "partidas.html",
            campeonato=campeonato,
            partidas_por_etapa=partidas_por_etapa,
            admin=admin_logado(),
        )

    @app.route("/campeonato/<int:campeonato_id>/classificacao")
    def campeonato_classificacao(campeonato_id):
        campeonato = CampeonatoService.buscar_campeonato(campeonato_id)
        classificacao = ClassificacaoService.consultar_classificacao(campeonato_id)
        return render_template(
            "classificacao.html",
            campeonato=campeonato,
            classificacao=classificacao,
            admin=admin_logado(),
        )

    @app.route("/campeonato/<int:campeonato_id>/eliminatorias")
    def campeonato_eliminatorias(campeonato_id):
        campeonato = CampeonatoService.buscar_campeonato(campeonato_id)
        duplas = EliminatoriaService.listar_duplas(campeonato_id)
        # Semifinais e final
        etapa_sf = Etapa.query.filter_by(campeonato_id=campeonato_id, tipo="semifinal").first()
        semifinais = []
        if etapa_sf:
            for p in Partida.query.filter_by(etapa_id=etapa_sf.id).order_by(Partida.numero.asc()).all():
                semifinais.append(PartidaService.detalhar_partida(p.id))
        etapa_final = Etapa.query.filter_by(campeonato_id=campeonato_id, tipo="final").first()
        final = None
        if etapa_final:
            p = Partida.query.filter_by(etapa_id=etapa_final.id).first()
            if p:
                final = PartidaService.detalhar_partida(p.id)
        return render_template(
            "eliminatorias.html",
            campeonato=campeonato,
            duplas=duplas,
            semifinais=semifinais,
            final=final,
            admin=admin_logado(),
        )

    # -------------------------- Admin dashboard --------------------------

    @app.route("/admin")
    @admin_obrigatorio
    def admin_dashboard():
        campeonatos = CampeonatoService.listar_campeonatos()
        inscricoes_por_campeonato = {
            campeonato.id: campeonato.inscricoes.count()
            for campeonato in campeonatos
        }
        estatisticas = {
            "total_inscritos": sum(inscricoes_por_campeonato.values()),
            "em_andamento": sum(c.status == "andamento" for c in campeonatos),
            "finalizados": sum(c.status == "finalizado" for c in campeonatos),
        }
        return render_template(
            "admin_dashboard.html",
            campeonatos=campeonatos,
            inscricoes_por_campeonato=inscricoes_por_campeonato,
            estatisticas=estatisticas,
        )

    @app.route("/admin/campeonatos")
    @admin_obrigatorio
    def admin_campeonatos():
        campeonatos = CampeonatoService.listar_campeonatos()
        return render_template("admin_campeonatos.html", campeonatos=campeonatos)

    @app.route("/admin/campeonato/novo", methods=["GET", "POST"])
    @admin_obrigatorio
    def admin_novo_campeonato():
        if request.method == "POST":
            try:
                CampeonatoService.criar_campeonato(
                    nome=request.form.get("nome"),
                    descricao=request.form.get("descricao") or None,
                    data=request.form.get("data") or None,
                    local=request.form.get("local") or None,
                )
                return resposta_sucesso("Campeonato criado com sucesso.")
            except NegocioException as e:
                return resposta_erro(str(e.mensagem))
        return render_template("admin_cadastro_campeonato.html")

    @app.route("/admin/campeonato/<int:campeonato_id>/editar", methods=["GET", "POST"])
    @admin_obrigatorio
    def admin_editar_campeonato(campeonato_id):
        campeonato = CampeonatoService.buscar_campeonato(campeonato_id)
        if request.method == "POST":
            try:
                CampeonatoService.editar_campeonato(
                    campeonato_id,
                    nome=request.form.get("nome"),
                    descricao=request.form.get("descricao") or None,
                    data=request.form.get("data") or None,
                    local=request.form.get("local") or None,
                    status=request.form.get("status") or None,
                )
                return resposta_sucesso("Campeonato atualizado com sucesso.")
            except NegocioException as e:
                return resposta_erro(str(e.mensagem))
        return render_template("admin_editar_campeonato.html", campeonato=campeonato)

    @app.route("/admin/campeonato/<int:campeonato_id>/excluir", methods=["POST"])
    @admin_obrigatorio
    def admin_excluir_campeonato(campeonato_id):
        try:
            CampeonatoService.excluir_campeonato(campeonato_id)
            return resposta_sucesso("Campeonato excluído com sucesso.")
        except NegocioException as e:
            return resposta_erro(str(e.mensagem))

    @app.route("/admin/campeonato/<int:campeonato_id>/status", methods=["POST"])
    @admin_obrigatorio
    def admin_alterar_status(campeonato_id):
        status = request.form.get("status") or (request.get_json() or {}).get("status")
        try:
            CampeonatoService.alterar_status(campeonato_id, status)
            return resposta_sucesso(f"Status alterado para {status}.")
        except NegocioException as e:
            return resposta_erro(str(e.mensagem))

    # -------------------------- Admin jogadores --------------------------

    @app.route("/admin/jogadores")
    @admin_obrigatorio
    def admin_jogadores():
        jogadores = JogadorService.listar_jogadores()
        return render_template("admin_jogadores.html", jogadores=jogadores)

    @app.route("/admin/jogador/novo", methods=["GET", "POST"])
    @admin_obrigatorio
    def admin_novo_jogador():
        if request.method == "POST":
            try:
                JogadorService.cadastrar_jogador(
                    nome=request.form.get("nome"),
                    contato=request.form.get("contato") or None,
                )
                return resposta_sucesso("Jogador cadastrado com sucesso.")
            except NegocioException as e:
                return resposta_erro(str(e.mensagem))
        return render_template("admin_cadastro_jogador.html")

    @app.route("/admin/jogador/<int:jogador_id>/editar", methods=["GET", "POST"])
    @admin_obrigatorio
    def admin_editar_jogador(jogador_id):
        jogador = JogadorService.buscar_jogador(jogador_id)
        if request.method == "POST":
            try:
                JogadorService.editar_jogador(
                    jogador_id,
                    nome=request.form.get("nome"),
                    contato=request.form.get("contato") or None,
                )
                return resposta_sucesso("Jogador atualizado com sucesso.")
            except NegocioException as e:
                return resposta_erro(str(e.mensagem))
        return render_template("admin_editar_jogador.html", jogador=jogador)

    @app.route("/admin/jogador/<int:jogador_id>/remover", methods=["POST"])
    @admin_obrigatorio
    def admin_remover_jogador(jogador_id):
        try:
            JogadorService.remover_jogador(jogador_id)
            return resposta_sucesso("Jogador removido com sucesso.")
        except NegocioException as e:
            return resposta_erro(str(e.mensagem))

    # -------------------------- Admin inscricoes --------------------------

    @app.route("/admin/campeonato/<int:campeonato_id>/inscricoes", methods=["GET", "POST"])
    @admin_obrigatorio
    def admin_inscricoes(campeonato_id):
        campeonato = CampeonatoService.buscar_campeonato(campeonato_id)
        jogadores = JogadorService.listar_jogadores()
        inscricoes = InscricaoService.listar_inscricoes(campeonato_id)
        if request.method == "POST":
            jogador_id = request.form.get("jogador_id")
            try:
                InscricaoService.inscrever_jogador(campeonato_id, int(jogador_id))
                return resposta_sucesso("Jogador inscrito com sucesso.")
            except NegocioException as e:
                return resposta_erro(str(e.mensagem))
        return render_template(
            "admin_inscricoes.html",
            campeonato=campeonato,
            jogadores=jogadores,
            inscricoes=inscricoes,
        )

    @app.route("/admin/inscricao/<int:inscricao_id>/cancelar", methods=["POST"])
    @admin_obrigatorio
    def admin_cancelar_inscricao(inscricao_id):
        try:
            InscricaoService.cancelar_inscricao(inscricao_id)
            return resposta_sucesso("Inscricao cancelada.")
        except NegocioException as e:
            return resposta_erro(str(e.mensagem))

    @app.route("/admin/campeonato/<int:campeonato_id>/encerrar-inscricoes", methods=["POST"])
    @admin_obrigatorio
    def admin_encerrar_inscricoes(campeonato_id):
        try:
            InscricaoService.encerrar_inscricoes(campeonato_id)
            CampeonatoService.alterar_status(campeonato_id, "inscricoes_encerradas")
            return resposta_sucesso("Inscricoes encerradas.")
        except NegocioException as e:
            return resposta_erro(str(e.mensagem))

    # -------------------------- Admin organizacao --------------------------

    @app.route("/admin/campeonato/<int:campeonato_id>/organizacao", methods=["GET", "POST"])
    @admin_obrigatorio
    def admin_organizacao(campeonato_id):
        campeonato = CampeonatoService.buscar_campeonato(campeonato_id)
        if request.method == "POST":
            try:
                resultado = OrganizacaoService.realizar_organizacao(campeonato_id)
                CampeonatoService.alterar_status(campeonato_id, "organizacao")
                return resposta_sucesso("Organizacao realizada com sucesso.", dados=resultado)
            except NegocioException as e:
                return resposta_erro(str(e.mensagem))
        grupos = OrganizacaoService.visualizar_grupos(campeonato_id)
        grupos_formados = bool(grupos) and "Sem grupo" not in grupos
        etapa_classificatoria = Etapa.query.filter_by(
            campeonato_id=campeonato_id, tipo="classificatoria"
        ).first()
        partidas_geradas = bool(
            etapa_classificatoria
            and Partida.query.filter_by(etapa_id=etapa_classificatoria.id).count()
        )
        return render_template(
            "admin_organizacao.html",
            campeonato=campeonato,
            grupos=grupos,
            grupos_formados=grupos_formados,
            partidas_geradas=partidas_geradas,
        )

    @app.route("/admin/campeonato/<int:campeonato_id>/ajustar-grupo", methods=["POST"])
    @admin_obrigatorio
    def admin_ajustar_grupo(campeonato_id):
        inscricao_id = request.form.get("inscricao_id")
        grupo = request.form.get("grupo")
        try:
            OrganizacaoService.ajustar_grupo(int(inscricao_id), grupo)
            return resposta_sucesso("Grupo atualizado.")
        except NegocioException as e:
            return resposta_erro(str(e.mensagem))

    # -------------------------- Admin partidas --------------------------

    @app.route("/admin/campeonato/<int:campeonato_id>/gerar-partidas", methods=["POST"])
    @admin_obrigatorio
    def admin_gerar_partidas(campeonato_id):
        try:
            partidas = PartidaService.gerar_partidas_classificatorias(campeonato_id)
            CampeonatoService.alterar_status(campeonato_id, "andamento")
            return resposta_sucesso(
                f"{len(partidas)} partidas geradas com sucesso.", dados=[p.id for p in partidas]
            )
        except NegocioException as e:
            return resposta_erro(str(e.mensagem))

    @app.route("/admin/partida/<int:partida_id>")
    @admin_obrigatorio
    def admin_detalhe_partida(partida_id):
        detalhe = PartidaService.detalhar_partida(partida_id)
        partida = PartidaService.buscar_partida(partida_id)
        return render_template(
            "admin_detalhe_partida.html",
            campeonato_id=partida.etapa.campeonato_id,
            **detalhe,
        )

    # -------------------------- Admin resultados --------------------------

    @app.route("/admin/partida/<int:partida_id>/resultado", methods=["GET", "POST"])
    @admin_obrigatorio
    def admin_resultado(partida_id):
        partida = PartidaService.buscar_partida(partida_id)
        detalhe = PartidaService.detalhar_partida(partida_id)
        if request.method == "POST":
            try:
                ResultadoService.registrar_resultado(
                    partida_id,
                    request.form.get("pontos_lado_a"),
                    request.form.get("pontos_lado_b"),
                )
                return resposta_sucesso("Resultado registrado com sucesso.")
            except NegocioException as e:
                return resposta_erro(str(e.mensagem))
        return render_template("admin_resultado.html", partida=partida, **detalhe)

    @app.route("/admin/partida/<int:partida_id>/resultado/editar", methods=["POST"])
    @admin_obrigatorio
    def admin_editar_resultado(partida_id):
        try:
            ResultadoService.editar_resultado(
                partida_id,
                request.form.get("pontos_lado_a"),
                request.form.get("pontos_lado_b"),
            )
            return resposta_sucesso("Resultado corrigido com sucesso.")
        except NegocioException as e:
            return resposta_erro(str(e.mensagem))

    # -------------------------- Admin classificacao --------------------------

    @app.route("/admin/campeonato/<int:campeonato_id>/calcular-classificacao", methods=["POST"])
    @admin_obrigatorio
    def admin_calcular_classificacao(campeonato_id):
        try:
            registros = ClassificacaoService.recalcular_classificacao(campeonato_id)
            return resposta_sucesso(
                "Classificacao calculada com sucesso.", dados=registros
            )
        except NegocioException as e:
            return resposta_erro(str(e.mensagem))

    # -------------------------- Admin eliminatorias --------------------------

    @app.route("/admin/campeonato/<int:campeonato_id>/gerar-duplas", methods=["POST"])
    @admin_obrigatorio
    def admin_gerar_duplas(campeonato_id):
        try:
            duplas = EliminatoriaService.gerar_duplas_eliminatorias(campeonato_id)
            return resposta_sucesso(
                "Duplas eliminatorias geradas com sucesso.", dados=duplas
            )
        except NegocioException as e:
            return resposta_erro(str(e.mensagem))

    @app.route("/admin/campeonato/<int:campeonato_id>/gerar-semifinais", methods=["POST"])
    @admin_obrigatorio
    def admin_gerar_semifinais(campeonato_id):
        try:
            semifinais = EliminatoriaService.gerar_semifinais(campeonato_id)
            CampeonatoService.alterar_status(campeonato_id, "andamento")
            return resposta_sucesso(
                "Semifinais geradas com sucesso.", dados=semifinais
            )
        except NegocioException as e:
            return resposta_erro(str(e.mensagem))

    @app.route("/admin/campeonato/<int:campeonato_id>/gerar-final", methods=["POST"])
    @admin_obrigatorio
    def admin_gerar_final(campeonato_id):
        try:
            final = EliminatoriaService.gerar_final(campeonato_id)
            return resposta_sucesso(
                "Final gerada com sucesso.", dados=final
            )
        except NegocioException as e:
            return resposta_erro(str(e.mensagem))

    @app.route("/admin/campeonato/<int:campeonato_id>/definir-campeao", methods=["POST"])
    @admin_obrigatorio
    def admin_definir_campeao(campeonato_id):
        try:
            campeao = EliminatoriaService.identificar_campeao(campeonato_id)
            return resposta_sucesso(
                "Campeao definido com sucesso.", dados=campeao
            )
        except NegocioException as e:
            return resposta_erro(str(e.mensagem))

    # -------------------------- API JSON --------------------------

    @app.route("/api/campeonatos", methods=["GET"])
    def api_listar_campeonatos():
        campeonatos = CampeonatoService.listar_campeonatos()
        return jsonify([c.to_dict() for c in campeonatos])

    @app.route("/api/campeonato/<int:campeonato_id>", methods=["GET"])
    def api_detalhe_campeonato(campeonato_id):
        c = CampeonatoService.buscar_campeonato(campeonato_id)
        return jsonify(c.to_dict())

    @app.route("/api/campeonato/<int:campeonato_id>/classificacao", methods=["GET"])
    def api_classificacao(campeonato_id):
        return jsonify(ClassificacaoService.consultar_classificacao(campeonato_id))

    @app.route("/api/campeonato/<int:campeonato_id>/duplas", methods=["GET"])
    def api_duplas(campeonato_id):
        return jsonify(EliminatoriaService.listar_duplas(campeonato_id))

    @app.route("/api/partida/<int:partida_id>", methods=["GET"])
    def api_partida(partida_id):
        return jsonify(PartidaService.detalhar_partida(partida_id))

    @app.route("/api/admin/login", methods=["POST"])
    def api_login_admin():
        dados = request.get_json(silent=True) or {}
        admin = AuthService.autenticar_admin(dados.get("username", ""), dados.get("senha", ""))
        if admin:
            session["admin_id"] = admin.id
            session["admin_username"] = admin.username
            session.permanent = True
            return jsonify({"sucesso": True, "admin": admin.to_dict()})
        return jsonify({"erro": "Credenciais invalidas"}), 401

    @app.route("/api/admin/logout", methods=["POST"])
    def api_logout_admin():
        session.clear()
        return jsonify({"sucesso": True})

    @app.errorhandler(404)
    def nao_encontrado(e):
        if request.path.startswith("/api/"):
            return jsonify({"erro": "Recurso nao encontrado"}), 404
        return render_template("erro_404.html"), 404

    @app.errorhandler(500)
    def erro_interno(e):
        db.session.rollback()
        if request.path.startswith("/api/"):
            return jsonify({"erro": "Erro interno do servidor"}), 500
        return render_template("erro_500.html"), 500

    return app
