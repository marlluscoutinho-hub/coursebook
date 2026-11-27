# Design System Canônico: Editorial Paper & Ink Brutalism (v2)

Este documento é a especificação de interface visual do ecossistema **CourseBook**.

---

## 1. Paleta de Cores e Variáveis Globais

| Token | Valor CSS | Aplicação |
| :--- | :--- | :--- |
| `var(--bg-paper)` | `#FBF8F1` | Fundo principal da página (papel creme suave). |
| `var(--bg-card)` | `#FFFFFF` | Fundo de cartões de leitura, exercícios e tabelas. |
| `var(--bg-terminal)` | `#111111` | Fundo de caixas de pseudocódigo e painéis de laboratório. |
| `var(--ink-primary)` | `#111111` | Tinta preta pura para títulos, textos de ênfase e bordas. |
| `var(--ink-secondary)` | `#3E3A33` | Tinta sépia/grafite para parágrafos de leitura contínua. |
| `var(--accent-amber)` | `#FBBF24` | Destaque âmbar/ouro para palavras-chave (`.kw`), badges e foco. |
| `var(--border-strong)` | `2px solid #111111` | Bordas pretas nítidas sem cantos arredondados. |
| `var(--shadow-brutal)` | `4px 4px 0 #111111` | Sombra vincada brutalista clássica. |

---

## 2. Caixas de Destaque Editorial (Callouts)

No formato Markdown v2, callouts utilizam diretivas `:::tipo [Título]`. No HTML rendered:
- `.canonical-callout.theorem`: Teoremas e proposições formais (fundo verde menta suave, sombra esmeralda).
- `.canonical-callout.key-idea`: Ideias-chave e modelos mentais (fundo âmbar suave).
- `.canonical-callout.invariant`: Invariantes de laço e indução matemática (fundo âmbar suave, sombra âmbar escuro).
- `.canonical-callout.analogy`: Analogias e pontes conceituais com o mundo real (tarja esquerda grossa).
- `.canonical-callout.definition`: Definições conceituais formais.
- `.canonical-callout.warning`: Alertas e pegadinhas analíticas comuns.
- `.canonical-callout.note`: Notas marginais e contexto histórico.
- `.canonical-callout.custom-callout`: Tipos especiais declarados com prefixo `x-` pelo curso.

---

## 3. Padrão de Pseudocódigo e Blocos de Código: `.clrs-pseudocode-box`

Blocos de código no texto utilizam syntax highlighting editorial com numeração de linhas:
- Palavras-chave: `<span class="kw">for</span>`, `<span class="kw">return</span>` (âmbar `#FBBF24`).
- Procedimentos: `<span class="proc-name">INSERTION-SORT</span>` (âmbar brilhante).
- Constantes e literais: `<span class="lit">NIL</span>`, `<span class="lit">true</span>`.
- Comentários: `<span class="cmt">// comentário</span>` (cinza suave `#888`).
- Fórmulas matemáticas dentro do código são permitidas via KaTeX inline (`$A[1..j-1]$`).

---

## 4. Laboratórios Interativos: `.lab-box` (Legado: `.workbench-box`)

Todo laboratório visual interativo utiliza a moldura:
- `.lab-header`: Título do laboratório em monoespaçado, status e controles principais.
- `.lab-body`: Área de simulação gráfica (DOM, SVG ou Canvas).
- `.lab-controls`: Barra de botões tácteis de ação e velocidade da simulação.
- `.lab-telemetry-strip`: Fita inferior monoespaçada exibindo valores de variáveis e passos da execução.

---

## 5. Rascunho nos Exercícios: `.scratchpad-box` (Legado: Bancada de Rascunho)

- Cada exercício conta com um editor de rascunho persistido localmente no navegador, permitindo ao estudante estruturar sua resposta antes de abrir o gabarito detalhado.

---

## 6. Diretrizes de Acessibilidade e Mobile

- **Alvos de Toque:** Todo botão, controle de laboratório e seletor de alternativa de quiz DEVE possuir área clicável de no mínimo `44px x 44px`.
- **Contenção Horizontal:** Nenhum elemento ou fórmula KaTeX pode causar transbordamento horizontal da página. Fórmulas display utilizam scroll horizontal interno com `-webkit-overflow-scrolling: touch`.
- **Controles de Toque em Laboratórios:** Laboratórios devem responder a eventos de ponteiro (`pointerdown`, `pointerup`), permitindo toque direto em celulares e tablets.
