#!/usr/bin/env python3
"""
course_tool.py - CLI Utilitário para o ecossistema CourseBook (v2 Modular).

Fornece comandos para:
1. inspect: Analisar PDFs de livros (detectando se são texto nativo ou escaneados).
2. extract: Extrair conteúdo textual ou páginas em PNG sob demanda com cache.
3. scaffold: Criar a estrutura moderna de módulos e aulas em JSON + Markdown.
4. validate: Validar conformidade contra schemas JSON, integridade de Markdown e callouts.
5. analyze: Avaliar cobertura pedagógica, dialética de quizzes e aderência mobile.
"""

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

OFFICIAL_CALLOUTS = {
    "theorem", "key-idea", "code", "invariant",
    "analogy", "definition", "warning", "note"
}

def run_cmd(cmd):
    """Executa comando shell e retorna código de saída, stdout e stderr."""
    res = subprocess.run(cmd, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    return res.returncode, res.stdout, res.stderr

# ==============================================================================
# COMANDO: inspect
# ==============================================================================
def cmd_inspect(args):
    pdf_path = os.path.abspath(args.pdf)
    if not os.path.exists(pdf_path):
        print(f"Erro: Arquivo PDF não encontrado: {pdf_path}", file=sys.stderr)
        sys.exit(1)

    file_size_mb = round(os.path.getsize(pdf_path) / (1024 * 1024), 2)
    
    ret, out, err = run_cmd(f"pdfinfo '{pdf_path}'")
    pages = 0
    title = ""
    author = ""
    if ret == 0:
        for line in out.splitlines():
            if line.startswith("Pages:"):
                pages = int(line.split(":", 1)[1].strip())
            elif line.startswith("Title:"):
                title = line.split(":", 1)[1].strip()
            elif line.startswith("Author:"):
                author = line.split(":", 1)[1].strip()

    sample_pages = [min(pages, max(1, p)) for p in [5, 15, 25, 40]]
    chars_per_sample = []
    for sp in sample_pages:
        _, txt, _ = run_cmd(f"pdftotext -f {sp} -l {sp} '{pdf_path}' -")
        chars_per_sample.append(len(txt.strip()))

    avg_chars = sum(chars_per_sample) / max(1, len(chars_per_sample))
    is_searchable = avg_chars > 200

    report = {
        "file_name": os.path.basename(pdf_path),
        "file_path": pdf_path,
        "file_size_mb": file_size_mb,
        "total_pages": pages,
        "metadata": {
            "title": title or None,
            "author": author or None
        },
        "searchable_text": is_searchable,
        "average_chars_per_sample_page": round(avg_chars, 1),
        "sample_pages_tested": sample_pages,
        "recommended_extraction_mode": "pdftotext" if is_searchable else "pdftoppm_images"
    }

    output_file = os.path.abspath(args.output)
    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)

    print(f"Sucesso: Inspeção concluída. Relatório em: {output_file}")
    print(f" - Páginas: {pages} | Tamanho: {file_size_mb} MB")
    print(f" - Modo recomendado: {report['recommended_extraction_mode']}")

# ==============================================================================
# COMANDO: extract
# ==============================================================================
def cmd_extract(args):
    pdf_path = os.path.abspath(args.pdf)
    if not os.path.exists(pdf_path):
        print(f"Erro: Arquivo PDF não encontrado: {pdf_path}", file=sys.stderr)
        sys.exit(1)

    start = max(1, args.start)
    end = max(start, args.end)
    out_file = os.path.abspath(args.output)
    os.makedirs(os.path.dirname(out_file), exist_ok=True)

    _, txt, _ = run_cmd(f"pdftotext -f {start} -l {min(start+2, end)} '{pdf_path}' -")
    has_text = len(txt.strip()) > 100

    use_images = args.force_images or (args.mode == "images") or (not has_text and args.mode != "text")

    if not use_images:
        cmd = f"pdftotext -f {start} -l {end} -layout '{pdf_path}' '{out_file}'"
        ret, _, err = run_cmd(cmd)
        if ret != 0:
            print(f"Erro na extração de texto: {err}", file=sys.stderr)
            sys.exit(1)
        print(f"Sucesso: Texto extraído (páginas {start} a {end}) em: {out_file}")
    else:
        cache_dir = os.path.abspath(args.cache_dir)
        os.makedirs(cache_dir, exist_ok=True)
        prefix = f"page_p{os.path.splitext(os.path.basename(pdf_path))[0][:10]}"
        
        cmd = f"pdftoppm -png -r {args.dpi} -f {start} -l {end} '{pdf_path}' '{os.path.join(cache_dir, prefix)}'"
        ret, _, err = run_cmd(cmd)
        if ret != 0:
            print(f"Erro na renderização de imagens: {err}", file=sys.stderr)
            sys.exit(1)

        imgs = sorted(list(Path(cache_dir).glob(f"{prefix}-*.png")))
        res_data = {
            "source_pdf": pdf_path,
            "start_page": start,
            "end_page": end,
            "dpi": args.dpi,
            "images": [str(p) for p in imgs]
        }
        with open(out_file, "w", encoding="utf-8") as f:
            json.dump(res_data, f, indent=2, ensure_ascii=False)
        print(f"Sucesso: Renderizadas {len(imgs)} imagens em cache. Manifesto salvo em: {out_file}")

# ==============================================================================
# COMANDO: scaffold (v2 Modular)
# ==============================================================================
def cmd_scaffold(args):
    base_dir = os.path.abspath(args.base_dir)
    slug = args.slug.strip().lower().replace(" ", "-")
    course_dir = os.path.join(base_dir, "courses", slug)
    modules_dir = os.path.join(course_dir, "modules")
    labs_dir = os.path.join(course_dir, "labs")

    os.makedirs(modules_dir, exist_ok=True)
    os.makedirs(labs_dir, exist_ok=True)

    # 1. course.json
    course_meta = {
        "id": slug,
        "title": args.title,
        "description": f"Curso interativo canônico baseado na obra '{args.title}' de {args.author}, com abordagem modular, laboratórios visuais e quizzes dialéticos.",
        "book": {
            "title": args.title,
            "authors": args.author,
            "edition": "Edição Canônica"
        },
        "contentPolicy": "paraphrase",
        "profile": "padrao",
        "modules": ["01-fundamentos"],
        "status": "in_development"
    }

    course_json_path = os.path.join(course_dir, "course.json")
    with open(course_json_path, "w", encoding="utf-8") as f:
        json.dump(course_meta, f, indent=2, ensure_ascii=False)

    # 2. profile.json padrão
    profile_data = {
        "id": "padrao",
        "lesson": ["intro", "text", "summary"],
        "module": ["lessons", "review", "quiz", "exercises"]
    }
    with open(os.path.join(course_dir, "profile.json"), "w", encoding="utf-8") as f:
        json.dump(profile_data, f, indent=2, ensure_ascii=False)

    # 3. Módulo 01 Scaffold
    mod1_dir = os.path.join(modules_dir, "01-fundamentos")
    lessons_dir = os.path.join(mod1_dir, "lessons")
    os.makedirs(lessons_dir, exist_ok=True)

    mod_json = {
        "id": "01-fundamentos",
        "code": "MÓDULO 01",
        "title": "Fundamentos e Conceitos Centrais",
        "chapters": "Capítulo 1",
        "pages": "pp. 1–30",
        "summary": "Introdução geral aos princípios, modelos conceituais e primeiras definições analíticas.",
        "lessons": ["01-visao-geral"]
    }
    with open(os.path.join(mod1_dir, "module.json"), "w", encoding="utf-8") as f:
        json.dump(mod_json, f, indent=2, ensure_ascii=False)

    # 4. Aula 01 Scaffold
    lesson1_dir = os.path.join(lessons_dir, "01-visao-geral")
    os.makedirs(lesson1_dir, exist_ok=True)

    lesson_json = {
        "id": "01-visao-geral",
        "title": "Visão Geral e Primeiros Princípios",
        "kind": "standard",
        "pages": "pp. 1–15",
        "blocks": [
            { "type": "intro", "file": "intro.md" },
            { "type": "text", "file": "aprofundamento.md" },
            { "type": "summary", "file": "resumo.md" }
        ]
    }
    with open(os.path.join(lesson1_dir, "lesson.json"), "w", encoding="utf-8") as f:
        json.dump(lesson_json, f, indent=2, ensure_ascii=False)

    with open(os.path.join(lesson1_dir, "intro.md"), "w", encoding="utf-8") as f:
        f.write("# Introdução Contextual\n\nEsta aula introduz os modelos mentais e fundamentos iniciais da obra.\n")

    with open(os.path.join(lesson1_dir, "aprofundamento.md"), "w", encoding="utf-8") as f:
        f.write("# Aprofundamento Analítico\n\nExplicação rigorosa dos conceitos matemáticos e procedimentos canônicos.\n\n:::key-idea [Modelo Mental]\nO entendimento das invariantes fundamentais precede a implementação técnica.\n:::\n")

    with open(os.path.join(lesson1_dir, "resumo.md"), "w", encoding="utf-8") as f:
        f.write("# Resumo da Aula\n\n- Conceito central 1\n- Conceito central 2\n")

    # 5. Quiz e Exercícios
    quiz_data = {
        "title": "Quizzes Dialéticos do Módulo 01",
        "questions": [
            {
                "id": "q1-1",
                "type": "multiple_choice",
                "reference": "Cap. 1, p. 10",
                "question": "Qual é a premissa fundamental do modelo proposto pelo autor?",
                "options": [
                    {
                        "letter": "A",
                        "text": "Alternativa conceitual incorreta mas plausível.",
                        "isCorrect": False,
                        "explanation": "Incorreta porque contradiz o axioma canônico apresentado no texto."
                    },
                    {
                        "letter": "B",
                        "text": "Definição correta do modelo analítico.",
                        "isCorrect": True,
                        "explanation": "Correta! Conforme demonstrado rigorosamente no Capítulo 1."
                    }
                ]
            }
        ]
    }
    with open(os.path.join(mod1_dir, "quiz.json"), "w", encoding="utf-8") as f:
        json.dump(quiz_data, f, indent=2, ensure_ascii=False)

    ex_data = {
        "title": "Exercícios e Problemas Canônicos",
        "exercises": [
            {
                "id": "ex1-1",
                "code": "EXERCÍCIO 01",
                "reference": "Exercício 1.1 (p. 20)",
                "title": "Análise Analítica do Modelo",
                "prompt": "Demonstre formalmente a propriedade fundamental discutida no capítulo.",
                "placeholder": "Estruture seu rascunho com hipóteses e etapas analíticas...",
                "solution": "Etapa 1: Definição dos limites. Etapa 2: Aplicação do método indutivo. Conclusão formal."
            }
        ]
    }
    with open(os.path.join(mod1_dir, "exercises.json"), "w", encoding="utf-8") as f:
        json.dump(ex_data, f, indent=2, ensure_ascii=False)

    report = {
        "version": "v2-modular",
        "course_slug": slug,
        "course_dir": course_dir,
        "modules_target": args.modules,
        "created_files": [
            "course.json", "profile.json",
            "modules/01-fundamentos/module.json",
            "modules/01-fundamentos/quiz.json",
            "modules/01-fundamentos/exercises.json",
            "modules/01-fundamentos/lessons/01-visao-geral/lesson.json"
        ]
    }

    output_file = os.path.abspath(args.output)
    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)

    print(f"Sucesso: Curso v2 scaffolded em: {course_dir}")

# ==============================================================================
# COMANDO: validate (v2 Modular)
# ==============================================================================
def cmd_validate(args):
    target_dir = os.path.abspath(args.course_dir)
    output_file = os.path.abspath(args.output)
    os.makedirs(os.path.dirname(output_file), exist_ok=True)

    errors = []
    warnings = []
    checked_files = []

    # Detectar se é v2 modular
    course_json = os.path.join(target_dir, "course.json")
    modules_dir = os.path.join(target_dir, "modules")

    if not os.path.exists(course_json):
        print(f"Erro: course.json não encontrado em {target_dir}", file=sys.stderr)
        sys.exit(1)

    # 1. Carregar course.json
    try:
        with open(course_json, "r", encoding="utf-8") as f:
            course_data = json.load(f)
        checked_files.append("course.json")
    except Exception as e:
        errors.append(f"course.json sintaxe JSON inválida: {str(e)}")
        course_data = {}

    custom_callouts = set(course_data.get("customCallouts", []))
    allowed_callouts = OFFICIAL_CALLOUTS.union(custom_callouts)

    # Validar campos essenciais de course.json
    for req in ["id", "title", "book", "description", "modules"]:
        if req not in course_data:
            errors.append(f"course.json: campo obrigatório ausente '{req}'")

    if "book" in course_data and not isinstance(course_data["book"], dict):
        errors.append("course.json: 'book' deve ser um objeto com title e authors")

    # 2. Validar cada módulo
    module_slugs = course_data.get("modules", [])
    for mod_slug in module_slugs:
        mod_dir = os.path.join(modules_dir, mod_slug)
        mod_json_path = os.path.join(mod_dir, "module.json")
        if not os.path.exists(mod_json_path):
            errors.append(f"Módulo '{mod_slug}': module.json não encontrado em {mod_dir}")
            continue

        checked_files.append(f"modules/{mod_slug}/module.json")
        try:
            with open(mod_json_path, "r", encoding="utf-8") as f:
                mod_data = json.load(f)
        except Exception as e:
            errors.append(f"{mod_json_path}: erro de JSON: {str(e)}")
            continue

        for req in ["id", "title", "lessons"]:
            if req not in mod_data:
                errors.append(f"{mod_json_path}: campo obrigatório ausente '{req}'")

        # 3. Validar Aulas
        lessons_dir = os.path.join(mod_dir, "lessons")
        lesson_slugs = mod_data.get("lessons", [])
        for l_slug in lesson_slugs:
            l_dir = os.path.join(lessons_dir, l_slug)
            l_json_path = os.path.join(l_dir, "lesson.json")
            if not os.path.exists(l_json_path):
                errors.append(f"Aula '{l_slug}': lesson.json não encontrado em {l_dir}")
                continue

            checked_files.append(f"modules/{mod_slug}/lessons/{l_slug}/lesson.json")
            try:
                with open(l_json_path, "r", encoding="utf-8") as f:
                    l_data = json.load(f)
            except Exception as e:
                errors.append(f"{l_json_path}: erro de JSON: {str(e)}")
                continue

            blocks = l_data.get("blocks", [])
            for b in blocks:
                btype = b.get("type")
                if btype in ["intro", "text", "summary"]:
                    bfile = b.get("file")
                    if not bfile:
                        errors.append(f"{l_json_path}: bloco '{btype}' sem campo 'file'")
                    else:
                        full_md_path = os.path.join(l_dir, bfile)
                        if not os.path.exists(full_md_path):
                            errors.append(f"{l_json_path}: arquivo Markdown '{bfile}' não existe")
                        else:
                            checked_files.append(f"modules/{mod_slug}/lessons/{l_slug}/{bfile}")
                            # Checagem de callouts
                            with open(full_md_path, "r", encoding="utf-8") as mdf:
                                md_text = mdf.read()
                                if len(md_text.strip()) == 0:
                                    warnings.append(f"{full_md_path}: arquivo Markdown vazio")
                                callouts_found = re.findall(r'^:::([a-zA-Z0-9_-]+)', md_text, flags=re.MULTILINE)
                                for c in callouts_found:
                                    if c not in allowed_callouts:
                                        errors.append(f"{full_md_path}: callout ':::{c}' não pertence ao catálogo oficial nem foi declarado em customCallouts")
                elif btype == "lab":
                    if "mobile" not in b:
                        errors.append(f"{l_json_path}: bloco 'lab' deve declarar campo 'mobile' ('full' | 'limited' | 'desktop-only')")
                    if b.get("source") == "custom" and not b.get("entry"):
                        errors.append(f"{l_json_path}: lab 'custom' deve especificar 'entry'")

        # 4. Validar quiz.json
        quiz_path = os.path.join(mod_dir, mod_data.get("quiz", "quiz.json"))
        if os.path.exists(quiz_path):
            checked_files.append(f"modules/{mod_slug}/quiz.json")
            try:
                with open(quiz_path, "r", encoding="utf-8") as qf:
                    qdata = json.load(qf)
                questions = qdata.get("questions", [])
                for idx, q in enumerate(questions):
                    for opt in q.get("options", []):
                        if not opt.get("explanation") or len(opt["explanation"].strip()) < 5:
                            errors.append(f"{quiz_path}: questão {q.get('id', idx+1)} possui alternativa ({opt.get('letter')}) sem explicação dialética")
            except Exception as e:
                errors.append(f"{quiz_path}: erro de JSON: {str(e)}")

        # 5. Validar exercises.json
        ex_path = os.path.join(mod_dir, mod_data.get("exercises", "exercises.json"))
        if os.path.exists(ex_path):
            checked_files.append(f"modules/{mod_slug}/exercises.json")
            try:
                with open(ex_path, "r", encoding="utf-8") as ef:
                    edata = json.load(ef)
                exercises = edata.get("exercises", [])
                for idx, ex in enumerate(exercises):
                    if not ex.get("solution") or len(ex["solution"].strip()) < 5:
                        errors.append(f"{ex_path}: exercício {ex.get('id', idx+1)} sem solução analítica passo a passo")
            except Exception as e:
                errors.append(f"{ex_path}: erro de JSON: {str(e)}")

    summary = {
        "all_passed": len(errors) == 0,
        "total_checked_files": len(checked_files),
        "checked_files": checked_files,
        "errors_count": len(errors),
        "warnings_count": len(warnings),
        "errors": errors,
        "warnings": warnings
    }

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)

    status_str = "APROVADO 100%" if summary["all_passed"] else f"FALHAS ENCONTRADAS ({len(errors)} erros)"
    print(f"Validação: {status_str} | Relatório em: {output_file}")
    if errors:
        for err in errors[:5]:
            print(f"  - [ERRO] {err}")
    if not summary["all_passed"]:
        sys.exit(1)

# ==============================================================================
# COMANDO: analyze
# ==============================================================================
def cmd_analyze(args):
    target_dir = os.path.abspath(args.course_dir)
    output_file = os.path.abspath(args.output)
    os.makedirs(os.path.dirname(output_file), exist_ok=True)

    course_json = os.path.join(target_dir, "course.json")
    if not os.path.exists(course_json):
        print(f"Erro: course.json não encontrado em {target_dir}", file=sys.stderr)
        sys.exit(1)

    with open(course_json, "r", encoding="utf-8") as f:
        course_data = json.load(f)

    modules_dir = os.path.join(target_dir, "modules")
    total_modules = 0
    total_lessons = 0
    total_labs = 0
    total_questions = 0
    total_exercises = 0
    all_distractors_justified = True

    for mod_slug in course_data.get("modules", []):
        total_modules += 1
        mod_dir = os.path.join(modules_dir, mod_slug)
        mod_json_path = os.path.join(mod_dir, "module.json")
        if os.path.exists(mod_json_path):
            with open(mod_json_path, "r", encoding="utf-8") as mf:
                mdata = json.load(mf)
            for l_slug in mdata.get("lessons", []):
                total_lessons += 1
                l_json_path = os.path.join(mod_dir, "lessons", l_slug, "lesson.json")
                if os.path.exists(l_json_path):
                    with open(l_json_path, "r", encoding="utf-8") as lf:
                        ldata = json.load(lf)
                    for b in ldata.get("blocks", []):
                        if b.get("type") == "lab":
                            total_labs += 1

        quiz_path = os.path.join(mod_dir, "quiz.json")
        if os.path.exists(quiz_path):
            with open(quiz_path, "r", encoding="utf-8") as qf:
                qdata = json.load(qf)
            questions = qdata.get("questions", [])
            total_questions += len(questions)
            for q in questions:
                for opt in q.get("options", []):
                    if not opt.get("explanation") or len(opt["explanation"].strip()) < 5:
                        all_distractors_justified = False

        ex_path = os.path.join(mod_dir, "exercises.json")
        if os.path.exists(ex_path):
            with open(ex_path, "r", encoding="utf-8") as ef:
                edata = json.load(ef)
            total_exercises += len(edata.get("exercises", []))

    analysis = {
        "course_title": course_data.get("title"),
        "total_modules": total_modules,
        "total_lessons": total_lessons,
        "total_interactive_labs": total_labs,
        "total_dialectical_questions": total_questions,
        "total_exercises_with_scratchpad": total_exercises,
        "pedagogical_rigor": {
            "all_quiz_distractors_explained": all_distractors_justified,
            "modular_lessons_per_module_avg": round(total_lessons / max(1, total_modules), 1),
            "content_policy": course_data.get("contentPolicy", "paraphrase")
        }
    }

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(analysis, f, indent=2, ensure_ascii=False)

    print(f"Sucesso: Análise pedagógica concluída. Relatório em: {output_file}")
    print(f" - Módulos: {total_modules} | Aulas: {total_lessons} | Labs: {total_labs}")
    print(f" - Quizzes Dialéticos: {total_questions} | Exercícios com Rascunho: {total_exercises}")

# ==============================================================================
# MAIN & ARGPARSE
# ==============================================================================
def main():
    parser = argparse.ArgumentParser(description="CourseBook Builder CLI (v2)")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # inspect
    p_inspect = subparsers.add_parser("inspect", help="Inspeciona PDF e detecta se é escaneado ou texto")
    p_inspect.add_argument("--pdf", required=True, help="Caminho do arquivo PDF")
    p_inspect.add_argument("--output", required=True, help="Arquivo JSON de saída")

    # extract
    p_extract = subparsers.add_parser("extract", help="Extrai texto ou renderiza páginas em imagem")
    p_extract.add_argument("--pdf", required=True, help="Caminho do arquivo PDF")
    p_extract.add_argument("--start", type=int, required=True, help="Página inicial (1-indexed)")
    p_extract.add_argument("--end", type=int, required=True, help="Página final (1-indexed)")
    p_extract.add_argument("--output", required=True, help="Arquivo de saída (texto ou JSON com paths)")
    p_extract.add_argument("--mode", choices=["auto", "text", "images"], default="auto", help="Modo de extração")
    p_extract.add_argument("--force-images", action="store_true", help="Força extração em imagens PNG")
    p_extract.add_argument("--dpi", type=int, default=150, help="Resolução DPI para renderização de imagens")
    p_extract.add_argument("--cache-dir", default="./.cache/pages", help="Diretório de cache de imagens")

    # scaffold
    p_scaffold = subparsers.add_parser("scaffold", help="Cria a estrutura modular v2 do curso")
    p_scaffold.add_argument("--slug", required=True, help="Slug do curso (ex: nilo-python)")
    p_scaffold.add_argument("--title", required=True, help="Título oficial do livro/curso")
    p_scaffold.add_argument("--author", required=True, help="Autor(es) da obra")
    p_scaffold.add_argument("--modules", type=int, default=1, help="Número de módulos planejados")
    p_scaffold.add_argument("--base-dir", default=".", help="Diretório raiz do projeto CourseBook")
    p_scaffold.add_argument("--output", required=True, help="Arquivo JSON com relatório de scaffold")

    # validate
    p_validate = subparsers.add_parser("validate", help="Valida conformidade técnica e pedagógica v2")
    p_validate.add_argument("--course-dir", required=True, help="Diretório do curso (ex: courses/nilo-python)")
    p_validate.add_argument("--output", required=True, help="Arquivo JSON com resumo da validação")

    # analyze
    p_analyze = subparsers.add_parser("analyze", help="Analisa fidelidade, cobertura pedagógica e métricas do curso")
    p_analyze.add_argument("--course-dir", required=True, help="Diretório do curso (ex: courses/nilo-python)")
    p_analyze.add_argument("--book-map", help="Arquivo JSON com o mapa extraído da obra (opcional)")
    p_analyze.add_argument("--output", required=True, help="Arquivo JSON com análise pedagógica")

    args = parser.parse_args()

    if args.command == "inspect":
        cmd_inspect(args)
    elif args.command == "extract":
        cmd_extract(args)
    elif args.command == "scaffold":
        cmd_scaffold(args)
    elif args.command == "validate":
        cmd_validate(args)
    elif args.command == "analyze":
        cmd_analyze(args)

if __name__ == "__main__":
    main()
