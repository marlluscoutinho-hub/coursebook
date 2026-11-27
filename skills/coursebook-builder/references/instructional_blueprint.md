# Blueprint Instrucional v2: Arquitetura Modular e Perfis de Aprendizagem

Este documento define os princípios pedagógicos e estruturais para a conversão de livros em cursos no **CourseBook (v2 Modular)**.

---

## 1. O Modelo Mental da Arquitetura Modular

Todo curso é composto por módulos temáticos. A unidade fundamental de cada módulo é a **Aula**:

```
[ AULA 01 ] ───► [ AULA 02 ] ───► [ REVISÃO DO MÓDULO ] ───► [ QUIZZES ] ───► [ EXERCÍCIOS ]
     │                                     │
     ├── 1. Introdução Contextual          └── Síntese estruturada
     ├── 2. Aprofundamento (Texto / Lab)       composta pelos resumos
     └── 3. Resumo da Aula                     de todas as aulas
```

### 1.1 A Estrutura da Aula
A aula é o átomo de aprendizado do CourseBook:
- **Introdução Contextual (`intro.md`):** Abre a aula situando o aluno, delimitando o escopo do capítulo e explicando claramente o que será visto e qual modelo mental será construído.
- **Modo Aprofundamento (`aprofundamento.md` e/ou Laboratório):**
  - Explicações conceituais profundas com toda a argumentação original do autor do livro, sem resumos rasos.
  - Fórmulas matemáticas rigorosas em $\LaTeX$ (KaTeX) no formato display ou inline.
  - Demonstrações analíticas passo a passo, invariantes de laço e intuição geométrica.
  - Pseudocódigo formatado e semanticamente destacado.
  - **Laboratório Interativo (`lab`):** Simulador visual tátil implementado em Vanilla JS nativo ou configurável via catálogo. Todo laboratório declara suporte a telas pequenas (`"mobile": "full" | "limited" | "desktop-only"`).
- **Resumo da Aula (`resumo.md`):** Síntese concisa das ideias-chave da aula para fixação rápida e consulta futura.

### 1.2 Revisão do Módulo
A revisão geral do módulo não é mais uma seção inicial isolada: ela é o fechamento integrador das aulas, agregando o resumo de cada aula do módulo para revisão consolidada antes da autoavaliação.

### 1.3 Quizzes Dialéticos (`quiz.json`)
- Questões conceituais de múltipla escolha ou verdadeiro/falso.
- **Rigor dialético obrigatório:** TODAS as alternativas (corretas e incorretas) devem conter explicações minuciosas (`explanation`), explicitando por que a opção está certa ou refutando o equívoco com base no livro.

### 1.4 Exercícios e Problemas Canônicos (`exercises.json`)
- Problemas clássicos selecionados do livro com enunciado claro (`prompt`).
- **Rascunho integrado:** Espaço dedicado para o estudante rascunhar hipóteses e soluções diretamente no navegador.
- **Solução analítica passo a passo (`solution`):** Demonstrações completas e gabaritos com rigor acadêmico.

---

## 2. Perfis Pedagógicos (`profile.json`)

O formato pedagógico é desacoplado do conteúdo. O curso define um perfil padrão, e aulas específicas podem sobrescrevê-lo:

| Perfil | Sequência da Aula | Caso de Uso |
|---|---|---|
| `padrao` | intro → text → summary | Teoria densa, algoritmos matemáticos, fundamentos. |
| `pratico` | intro → lab → text → summary | Programação prática, simulações interativas em primeiro plano. |
| `problema-primeiro` | intro → exercises → text → summary | Aprendizagem baseada em desafios e resolução de problemas. |

---

## 3. Catálogo de Callouts Editorial

As caixas de destaque padronizadas no Markdown utilizam diretivas com o catálogo oficial:
- `:::theorem [Título]` — Teoremas, lemas e definições formais fechadas.
- `:::key-idea [Título]` — Princípios arquiteturais e intuições fundamentais.
- `:::code [Linguagem]` — Blocos de pseudocódigo ou código editorial.
- `:::invariant [Título]` — Invariantes de laço, estados seguros e propriedades conservadas.
- `:::analogy [Título]` — Metáforas didáticas e pontes conceituais com o mundo real.
- `:::definition [Título]` — Definições terminológicas.
- `:::warning [Título]` — Pegadinhas conceituais e armadilhas comuns.
- `:::note [Título]` — Notas marginais e observações históricas.
- `:::x-[nome]` — Callouts especiais declarados explicitamente em `customCallouts` no `course.json`.

---

## 4. Cuidados com Direitos Autorais

- O livro deve sempre ser citado como título de referência no `course.json` com título, autores e edição.
- O conteúdo é primordialmente **paráfrase analítica e estruturação didática**. Citações literais devem ser curtas, delimitadas por aspas e acompanhadas da página de referência.
