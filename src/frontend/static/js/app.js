// Liga Beach Tennis — Scripts do frontend

document.addEventListener("DOMContentLoaded", () => {
  // Fecha alertas apos 5 segundos
  const alertas = document.querySelectorAll(".alerta");
  alertas.forEach((alerta) => {
    setTimeout(() => {
      alerta.style.opacity = "0";
      setTimeout(() => alerta.remove(), 300);
    }, 5000);
  });

  // Confirma acoes destrutivas
  const formsConfirm = document.querySelectorAll("form[data-confirm]");
  formsConfirm.forEach((form) => {
    form.addEventListener("submit", (event) => {
      const mensagem = form.dataset.confirm || "Tem certeza que deseja executar esta acao?";
      if (!confirm(mensagem)) {
        event.preventDefault();
      }
    });
  });

  // Habilita/desabilita botoes conforme estado (exemplo simples)
  const botoesBloqueados = document.querySelectorAll(".botao-bloqueado");
  botoesBloqueados.forEach((botao) => {
    botao.addEventListener("click", (event) => {
      event.preventDefault();
      alert("Esta operacao nao esta disponível para a etapa atual do campeonato.");
    });
  });
});

// Funcao auxiliar para chamar a API JSON
async function apiFetch(path, options = {}) {
  const headers = { "Content-Type": "application/json", ...options.headers };
  const resposta = await fetch(path, { ...options, headers });
  if (!resposta.ok) {
    const erro = await resposta.json().catch(() => ({}));
    throw new Error(erro.erro || "Erro na requisição");
  }
  return resposta.json();
}

window.apiFetch = apiFetch;
