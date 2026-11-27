---
name: coursebook-builder
description: >-
  Transforms technical and canonical books (searchable or scanned PDFs) into interactive modular courses within the CourseBook ecosystem. Follows a strict staged pipeline: curriculum planning, home card & module 1 scaffolding, deep module construction (lessons with in-depth/review modes, dialectical quizzes, canonical exercises, and interactive workbenches), and automated quality validation.
---

# CourseBook Builder (v2 Modular)

## Overview

O **CourseBook Builder** é a skill canônica para transformar livros técnicos e canônicos em cursos modulares interativos no ecossistema CourseBook.

A arquitetura adota a tríade operacional **Extrator ➔ Escritor ➔ Analisador**:
1. **Extrator:** Mapeia a estrutura da obra (sumário, capítulos, densidade textual e conceitos) em um arquivo estruturado `book-map.json`.
2. **Escritor:** Gera o conteúdo curricular em **JSON + Markdown puro com KaTeX**, organizado em Aulas (`intro.md`, `aprofundamento.md`, `resumo.md`), Laboratórios interativos tácteis, Quizzes dialéticos e Exercícios práticos com rascunho.
3. **Analisador:** Audita os schemas JSON, valida a integridade de links e callouts editoriais, avalia a fidelidade e cobertura pedagógica da obra e confirma a aderência a dispositivos móveis.

---

## Estrutura de Arquivos Gerada para Cursos v2

```
courses/<id>/
  course.json                 # Metadados do curso e citação do livro (course.schema.json)
  profile.json                # Perfil pedagógico do curso (profile.schema.json)
  modules/
    01-<slug>/
      module.json             # Metadados e lista de aulas (module.schema.json)
      lessons/
        01-<slug>/
          lesson.json         # Blocos da aula (lesson.schema.json)
          intro.md            # Introdução contextual
          aprofundamento.md   # Texto aprofundado com LaTeX e callouts
          resumo.md           # Resumo para fixação e revisão do módulo
      quiz.json               # 10 questões dialéticas com todas alternativas comentadas
      exercises.json          # 8 exercícios clássicos com resolução analítica
  labs/                       # Laboratórios interativos opcionais em JS nativo
```

---

## Utility Scripts (`course_tool.py`)

A skill conta com a CLI `~/.gemini/config/skills/coursebook-builder/scripts/course_tool.py`:

### 1. `inspect`
Analisa o PDF, verifica quantidade de páginas, calcula densidade média de caracteres e detecta se o arquivo é texto nativo ou escaneado (imagens).
```bash
python3 ~/.gemini/config/skills/coursebook-builder/scripts/course_tool.py inspect \
  --pdf livro.pdf \
  --output book-map.json
```

### 2. `extract`
Extrai o conteúdo das páginas correspondentes a um módulo. Se o PDF for nativo, extrai texto via `pdftotext`. Se for escaneado (ou com `--force-images`), renderiza as páginas em PNG a 150 DPI na pasta de cache `.cache/pages/`.
```bash
python3 ~/.gemini/config/skills/coursebook-builder/scripts/course_tool.py extract \
  --pdf livro.pdf --start 1 --end 35 --output /tmp/module1_text.txt
```

### 3. `scaffold` (v2)
Cria a pasta do novo curso com a estrutura modular v2 (`modules/`, `lessons/`, templates de `course.json` e `profile.json`).
```bash
python3 ~/.gemini/config/skills/coursebook-builder/scripts/course_tool.py scaffold \
  --slug "nilo-python" \
  --title "Introdução à Programação com Python" \
  --author "Nilo Ney Coutinho Menezes" \
  --modules 12 \
  --base-dir "." \
  --output "/tmp/scaffold_report.json"
```

### 4. `validate` (v2)
Audita todo o curso: valida todos os arquivos JSON contra seus schemas oficiais em `schema/`, verifica a presença e conteúdo dos arquivos Markdown, checa a integridade dos callouts e confirma alvos de toque e campos mobile dos laboratórios.
```bash
python3 ~/.gemini/config/skills/coursebook-builder/scripts/course_tool.py validate \
  --course-dir "courses/nilo-python" \
  --output "/tmp/validation_report.json"
```

### 5. `analyze` (v2)
Compara os módulos e aulas gerados com o `book-map.json`, calculando métricas de cobertura de tópicos, fidelidade analítica e ausência de distratores sem comentário.
```bash
python3 ~/.gemini/config/skills/coursebook-builder/scripts/course_tool.py analyze \
  --course-dir "courses/nilo-python" \
  --book-map "book-map.json" \
  --output "/tmp/analysis_report.json"
```

---

## Workflow Operacional Detalhado

### Etapa 1: Planejamento Pedagógico & Blueprint Curricular
1. Execute `course_tool.py inspect` no livro fornecido para gerar o mapa do livro.
2. Identifique o sumário, partes, capítulos e páginas.
3. Proponha ao usuário uma divisão coesa em módulos (número de módulos, títulos, capítulos/páginas abrangidos, objetivos centrais e proposta de laboratório interativo para cada um).
4. **REGRA DE OURO:** Aguarde a aprovação formal do usuário antes de criar pastas ou arquivos de conteúdo.

### Etapa 2: Scaffold & Construção do Módulo 01
1. Execute `course_tool.py scaffold` para gerar a estrutura em diretórios do curso.
2. Extraia o conteúdo das páginas do Módulo 01 com `course_tool.py extract`.
3. Para cada aula do módulo, crie o trio canônico:
   - `intro.md`: Contextualização de abertura.
   - `aprofundamento.md`: Teoria completa, pseudocódigo numerado e callouts editoriais.
   - `resumo.md`: Síntese dedicada das ideias-chave de cada aula (a revisão do módulo agrega diretamente o bloco de revisão de cada aula/unidade temática, sem se limitar a pilares artificiais).
4. Escreva `quiz.json` (questões dialéticas com todas as alternativas justificadas) e `exercises.json` (problemas clássicos com solução passo a passo e rascunho).
5. Se o módulo contiver simulação interativa, estruture o laboratório em `labs/` declarando suporte mobile (`"mobile": "full" | "limited" | "desktop-only"`).
6. Execute `course_tool.py validate` e `course_tool.py analyze` para auditoria 100% verde.
7. Apresente o Módulo 01 ao usuário para validação e refinamento.

### Etapa 3: Módulos Subsequentes e Publicação
1. Proceda com a escrita iterativa de cada módulo subsequente.
2. Rode `course_tool.py validate` a cada módulo finalizado.
3. Atualize o `README.md` com a nova obra no catálogo do CourseBook.

---

## Princípios de Qualidade Inegociáveis

1. **Anti-superficialidade:** Nunca substitua argumentação formal ou deduções matemáticas por resumos rápidos em tópicos. O aluno deve obter a profundidade da obra integral.
2. **Dialética Completa no Quiz:** Todo distrator incorreto deve explicar claramente por que está errado e qual armadilha de raciocínio ele representa.
3. **Direitos Autorais e Citações:** O texto é estruturado em paráfrase analítica de alto nível, creditando sempre o autor e a obra original.
