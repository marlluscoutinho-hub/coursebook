/**
 * COURSEBOOK — MÓDULO CANÔNICO TEMPLATE
 * Arquitetura Canônica de 4 Etapas:
 * 1. Aulas & Aprofundamento (com Laboratório Interativo e Introdução)
 * 2. Revisão do Módulo (Síntese dos pilares conceituais)
 * 3. Quizzes Dialéticos (10 questões comentadas alternativa por alternativa)
 * 4. Exercícios Práticos (8 problemas com guia de resposta e demonstração passo a passo)
 */

(function () {
  "use strict";

  const MODULE_ID = 1; // Substituir pelo ID numérico do módulo

  // ========================================================================
  // SEÇÃO DE REVISÃO (Exibida quando o aluno ativa o Modo Revisão na Aula)
  // ========================================================================
  const revisao = {
    subtitle: "Síntese dos Fundamentos e Pilares Conceituais",
    intro: `Visão geral concisa dos conceitos centrais apresentados neste módulo, ideal para consulta rápida antes de avaliações ou para estudantes que buscam recapitulação de conceitos conhecidos.`,
    pillars: [
      {
        tag: "[ REVISÃO UNIDADE 1.1 • FUNDAMENTOS ]",
        title: "Síntese dos Conceitos da Unidade 1.1",
        body: "<p>Síntese aprofundada dos conceitos, definições e formulações da Unidade 1.1.</p>"
      },
      {
        tag: "[ REVISÃO UNIDADE 1.2 • ESTRUTURAS ]",
        title: "Síntese dos Conceitos da Unidade 1.2",
        body: "<p>Síntese aprofundada dos conceitos, propriedades e invariantes da Unidade 1.2.</p>"
      },
      {
        tag: "[ REVISÃO UNIDADE 1.3 • COMPLEXIDADE ]",
        title: "Síntese dos Conceitos da Unidade 1.3",
        body: "<p>Síntese aprofundada dos limites assintóticos e modelos da Unidade 1.3.</p>"
      },
      {
        tag: "[ REVISÃO UNIDADE 1.4 • APLICAÇÕES ]",
        title: "Síntese dos Conceitos da Unidade 1.4",
        body: "<p>Síntese aprofundada das aplicações práticas e trade-offs da Unidade 1.4.</p>"
      },
      {
        tag: "[ REVISÃO UNIDADE 1.5 • IMPLEMENTAÇÃO ]",
        title: "Síntese dos Conceitos da Unidade 1.5",
        body: "<p>Síntese aprofundada das técnicas de implementação e armadilhas da Unidade 1.5.</p>"
      }
      // Nota: Incluir um bloco de revisão para CADA unidade temática do módulo (1.1 a 1.N)
    ],
    checklist: [
      "Compreendo a definição formal e as condições de contorno dos algoritmos abordados.",
      "Sei derivar a análise de complexidade temporal e espacial no pior caso.",
      "Identifico os invariantes de laço e as etapas de demonstração de corretude.",
      "Consigo implementar os procedimentos canônicos sem ambiguidades de índice.",
      "Reconheço quando utilizar a abordagem deste módulo em contraposição a métodos ingênuos."
    ]
  };

  // ========================================================================
  // SEÇÃO DE UNIDADES DE APROFUNDAMENTO (Modo Padrão da Aula)
  // ========================================================================
  const unidades = [
    {
      id: "u1-1",
      code: "1.1",
      title: "Título da Primeira Unidade de Aprofundamento",
      reading: "pp. 10–25",
      content: `
        <h3>1. Fundamentação Teórica Rigorosa</h3>
        <p>Texto analítico e exaustivo explicando os conceitos da obra sem atalhos ou resumos superficiais. Fórmulas em KaTeX: $\\Theta(n \\lg n)$, limites $\\lim_{n \\to \\infty} f(n)/g(n)$.</p>

        <!-- Padrão Canônico de Pseudocódigo Editorial Brutalista -->
        <div class="clrs-pseudocode-box">
          <div class="pseudocode-header">
            <span class="proc-name">NOME-DO-PROCEDIMENTO(A, p, r)</span>
            <span>[ CAPÍTULO X.Y • COMPLEXIDADE O(N) ]</span>
          </div>
          <div class="pseudocode-lines">
            <div class="code-line"><span class="line-num">1</span><span class="line-content">n = A.comprimento</span></div>
            <div class="code-line"><span class="line-num">2</span><span class="line-content"><span class="kw">for</span> i = 1 <span class="kw">to</span> n - 1</span></div>
            <div class="code-line"><span class="line-num">3</span><span class="line-content">&nbsp;&nbsp;&nbsp;&nbsp;chave = A[i]</span></div>
            <div class="code-line"><span class="line-num">4</span><span class="line-content">&nbsp;&nbsp;&nbsp;&nbsp;<span class="cmt">// Linha de comentário canônico</span></span></div>
            <div class="code-line"><span class="line-num">5</span><span class="line-content"><span class="kw">return</span> A</span></div>
          </div>
        </div>

        <!-- Teorema / Demonstração Formal -->
        <div class="canonical-callout theorem">
          <span class="callout-tag">[ TEOREMA X.Y • DEMONSTRAÇÃO FORMAL ]</span>
          <strong>Enunciado do Teorema:</strong> Texto formal do teorema da obra.
          <br><br>
          <em>Demonstração:</em> Prova passo a passo por indução ou contradição com finalizador $\\blacksquare$.
        </div>

        <!-- Ponto de Montagem do Laboratório Interativo na Aula 1 -->
        <div id="workbench-mod1-mount"></div>
      `
    }
    // Adicionar unidades 2 a 6 conforme o planejamento aprovado
  ];

  // ========================================================================
  // LABORATÓRIO INTERATIVO (Vanilla JS, sem dependências externas)
  // ========================================================================
  function initLabs() {
    const mount = document.getElementById("workbench-mod1-mount");
    if (!mount || mount.dataset.initialized === "true") return;
    mount.dataset.initialized = "true";

    mount.innerHTML = `
      <div class="workbench-box lab-box" style="margin-top:1.5rem;">
        <div class="workbench-header lab-header">
          <span class="workbench-title">Laboratório Interativo • Simulador Visual do Algoritmo</span>
          <span class="bracket-tag amber">Vanilla JS Nativo</span>
        </div>
        <div class="workbench-body lab-body">
          <p style="font-size:0.88rem;color:var(--ink-secondary);margin-bottom:0.9rem;">
            Ajuste os parâmetros abaixo e execute o algoritmo passo a passo para visualizar os estados internos.
          </p>
          <div style="display:flex;gap:0.5rem;flex-wrap:wrap;margin-bottom:1rem;">
            <button id="wb-step-btn" class="wb-btn primary">Próximo Passo</button>
            <button id="wb-reset-btn" class="wb-btn">Reiniciar</button>
          </div>
          <div id="wb-canvas" style="padding:1rem;background:var(--bg-paper);border:var(--border-thin);font-family:var(--font-mono);margin-bottom:0.75rem;">
            Pronto para execução.
          </div>
          <div id="wb-log" class="wb-log-panel" style="font-size:0.75rem;padding:0.6rem;background:var(--bg-terminal);color:var(--ink-on-dark);">
            [LOG] Inicializado com sucesso.
          </div>
        </div>
      </div>
    `;

    // Lógica interativa dos botões
    const stepBtn = document.getElementById("wb-step-btn");
    const resetBtn = document.getElementById("wb-reset-btn");
    const logEl = document.getElementById("wb-log");
    let stepCount = 0;

    if (stepBtn) {
      stepBtn.onclick = () => {
        stepCount++;
        if (logEl) logEl.textContent = `[PASSO ${stepCount}] Estado interno atualizado.`;
      };
    }
    if (resetBtn) {
      resetBtn.onclick = () => {
        stepCount = 0;
        if (logEl) logEl.textContent = `[Reset] Laboratório reiniciado.`;
      };
    }
  }

  // ========================================================================
  // SEÇÃO 2: QUIZZES DE FIXAÇÃO (10 Questões Dialéticas Comentadas)
  // ========================================================================
  const quizzes = [
    {
      id: "q1-1",
      question: "Qual é o comportamento assintótico no pior caso do algoritmo apresentado?",
      options: [
        { text: "Linear O(n)", correct: false, explanation: "Incorreta. O pior caso requer n iterações..." },
        { text: "Quadrático O(n²)", correct: true, explanation: "Correta! Pelo Teorema X.Y, quando a entrada está invertida..." },
        { text: "Logarítmico O(lg n)", correct: false, explanation: "Incorreta. O espaço de busca não é reduzido pela metade..." },
        { text: "Constante O(1)", correct: false, explanation: "Incorreta. O algoritmo sempre examina os elementos..." }
      ]
    }
    // Adicionar q1-2 até q1-10 com gabarito comentado alternativa por alternativa
  ];

  // ========================================================================
  // SEÇÃO 3: EXERCÍCIOS PRÁTICOS (8 Problemas Canônicos Resolvidos)
  // ========================================================================
  const exercicios = [
    {
      id: "ex1-1",
      title: "Exercício X.Y-1: Demonstração Formal do Limite Inferior",
      prompt: "Demonstre analiticamente que para qualquer entrada de tamanho n...",
      solution: `
        <p><strong>Demonstração Passo a Passo:</strong></p>
        <ol>
          <li>Identificamos a relação de recorrência base: $T(n) = 2T(n/2) + cn$.</li>
          <li>Aplicamos o método da árvore de recursão para expandir os níveis.</li>
          <li>Concluímos pelo Teorema Mestre que $T(n) = \\Theta(n \\lg n)$. $\\blacksquare$</li>
        </ol>
      `
    }
    // Adicionar ex1-2 até ex1-8 com soluções completas
  ];

  // ========================================================================
  // REGISTRO GLOBAL DO MÓDULO NO COURSEBOOK
  // ========================================================================
  const register = (typeof window !== "undefined") && (window.registerCourseModule || window.registerCodexModule);
  if (typeof register === "function") {
    register(MODULE_ID, {
      revisao,
      unidades,
      initLabs,
      initWorkbenches: initLabs,
      quizzes,
      exercicios
    });
  }
})();
