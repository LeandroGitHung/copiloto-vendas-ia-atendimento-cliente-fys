#!/usr/bin/env python3
"""
DIO Agent — Skill: generate-pdf
Gera um PDF a partir de um arquivo Markdown ou texto direto.
Dependência: reportlab (pip3 install reportlab)
"""

import argparse
import os
import sys
import re
import textwrap

def ensure_reportlab():
    try:
        import reportlab
    except ImportError:
        print("⚙️  reportlab não encontrado. Instalando...")
        import subprocess
        # Instala versão compatível com Python 3.9+
        result = subprocess.run(
            [sys.executable, "-m", "pip", "install", "reportlab<4.0", "--quiet"],
            capture_output=True
        )
        if result.returncode != 0:
            print("❌ Não foi possível instalar o reportlab automaticamente.")
            print('   Execute: pip3 install "reportlab<4.0"')
            sys.exit(1)
        print("✅ reportlab instalado com sucesso!")

ensure_reportlab()

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, HRFlowable, Table, TableStyle, ListFlowable, ListItem
)
from reportlab.lib.enums import TA_LEFT, TA_CENTER

# ── Paleta DIO ───────────────────────────────────────────────────────────────
DIO_PURPLE  = colors.HexColor("#8B5CF6")
DIO_DARK    = colors.HexColor("#1E1B4B")
DIO_GRAY    = colors.HexColor("#6B7280")
DIO_LIGHT   = colors.HexColor("#F3F4F6")
DIO_SUCCESS = colors.HexColor("#10B981")
DIO_WARN    = colors.HexColor("#F59E0B")

def build_styles():
    base = getSampleStyleSheet()
    styles = {}
    styles["title"] = ParagraphStyle("title",
        parent=base["Normal"], fontSize=22, leading=28,
        textColor=DIO_DARK, fontName="Helvetica-Bold", spaceAfter=4)
    styles["subtitle"] = ParagraphStyle("subtitle",
        parent=base["Normal"], fontSize=11, textColor=DIO_GRAY,
        fontName="Helvetica", spaceAfter=12)
    styles["h1"] = ParagraphStyle("h1",
        parent=base["Normal"], fontSize=16, leading=22,
        textColor=DIO_PURPLE, fontName="Helvetica-Bold", spaceBefore=14, spaceAfter=4)
    styles["h2"] = ParagraphStyle("h2",
        parent=base["Normal"], fontSize=13, leading=18,
        textColor=DIO_DARK, fontName="Helvetica-Bold", spaceBefore=10, spaceAfter=3)
    styles["h3"] = ParagraphStyle("h3",
        parent=base["Normal"], fontSize=11, leading=16,
        textColor=DIO_GRAY, fontName="Helvetica-Bold", spaceBefore=8, spaceAfter=2)
    styles["body"] = ParagraphStyle("body",
        parent=base["Normal"], fontSize=10, leading=15,
        textColor=colors.HexColor("#111827"), spaceAfter=4)
    styles["bullet"] = ParagraphStyle("bullet",
        parent=base["Normal"], fontSize=10, leading=14,
        textColor=colors.HexColor("#111827"), leftIndent=14, spaceAfter=2)
    styles["code"] = ParagraphStyle("code",
        parent=base["Normal"], fontSize=9, leading=13,
        fontName="Courier", textColor=colors.HexColor("#1f2937"),
        backColor=colors.HexColor("#F9FAFB"), leftIndent=10, rightIndent=10,
        spaceAfter=6, spaceBefore=4)
    styles["note"] = ParagraphStyle("note",
        parent=base["Normal"], fontSize=9, leading=13,
        textColor=DIO_GRAY, leftIndent=10, spaceAfter=4)
    return styles

def md_inline(text):
    """Converte formatação inline de markdown para markup do ReportLab."""
    # Bold+italic ***text***
    text = re.sub(r'\*\*\*(.+?)\*\*\*', r'<b><i>\1</i></b>', text)
    # Bold **text**
    text = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', text)
    # Italic *text*
    text = re.sub(r'\*(.+?)\*', r'<i>\1</i>', text)
    # Code `text`
    text = re.sub(r'`([^`]+)`', r'<font face="Courier" size="9">\1</font>', text)
    # Links [label](url) → label
    text = re.sub(r'\[([^\]]+)\]\([^\)]+\)', r'\1', text)
    # Strikethrough ~~text~~
    text = re.sub(r'~~(.+?)~~', r'<strike>\1</strike>', text)
    return text

def parse_markdown(md_text, styles):
    """Converte markdown em elementos do ReportLab."""
    elements = []
    lines = md_text.splitlines()
    i = 0
    in_code_block = False
    code_buffer = []
    in_table = False
    table_rows = []

    while i < len(lines):
        line = lines[i]

        # Bloco de código
        if line.strip().startswith("```"):
            if not in_code_block:
                in_code_block = True
                code_buffer = []
            else:
                in_code_block = False
                code_text = "\n".join(code_buffer)
                # Quebra linhas longas
                wrapped = []
                for cl in code_buffer:
                    if len(cl) > 90:
                        wrapped.extend(textwrap.wrap(cl, 90))
                    else:
                        wrapped.append(cl)
                for cl in wrapped:
                    elements.append(Paragraph(cl.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;"), styles["code"]))
                elements.append(Spacer(1, 4))
            i += 1
            continue

        if in_code_block:
            code_buffer.append(line)
            i += 1
            continue

        # Linha em branco
        if not line.strip():
            if in_table:
                # Fechar tabela
                in_table = False
                _flush_table(table_rows, elements)
                table_rows = []
            else:
                elements.append(Spacer(1, 6))
            i += 1
            continue

        # Tabela markdown
        if "|" in line:
            if not in_table:
                in_table = True
                table_rows = []
            # Separador de cabeçalho
            if re.match(r'^\|?[\s\-\|:]+\|', line):
                i += 1
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            table_rows.append(cells)
            i += 1
            continue
        else:
            if in_table:
                in_table = False
                _flush_table(table_rows, elements)
                table_rows = []

        # Título H1 (#)
        m = re.match(r'^(#{1,3})\s+(.*)', line)
        if m:
            level = len(m.group(1))
            text = md_inline(m.group(2).strip())
            key = ["h1","h2","h3"][level-1]
            elements.append(Paragraph(text, styles[key]))
            if level == 1:
                elements.append(HRFlowable(width="100%", thickness=1,
                    color=DIO_PURPLE, spaceAfter=6))
            i += 1
            continue

        # Citação / nota (> texto)
        if line.strip().startswith(">"):
            text = md_inline(line.strip().lstrip(">").strip())
            elements.append(Paragraph(f"<i>{text}</i>", styles["note"]))
            i += 1
            continue

        # Lista com marcadores (-, *, +)
        m = re.match(r'^(\s*)[-*+]\s+(.*)', line)
        if m:
            indent = len(m.group(1))
            text = md_inline(m.group(2))
            bullet = "•" if indent == 0 else "◦"
            left = 14 + indent * 10
            style = ParagraphStyle("bl", parent=styles["bullet"], leftIndent=left)
            elements.append(Paragraph(f"{bullet}  {text}", style))
            i += 1
            continue

        # Lista numerada
        m = re.match(r'^(\s*)\d+\.\s+(.*)', line)
        if m:
            text = md_inline(m.group(2))
            elements.append(Paragraph(f"   {text}", styles["bullet"]))
            i += 1
            continue

        # Separador ---
        if re.match(r'^[-_\*]{3,}\s*$', line):
            elements.append(HRFlowable(width="100%", thickness=0.5,
                color=DIO_GRAY, spaceBefore=4, spaceAfter=4))
            i += 1
            continue

        # Parágrafo normal
        text = md_inline(line.strip())
        if text:
            elements.append(Paragraph(text, styles["body"]))
        i += 1

    # Fechar tabela pendente
    if in_table and table_rows:
        _flush_table(table_rows, elements)

    return elements

def _flush_table(rows, elements):
    if not rows:
        return
    max_cols = max(len(r) for r in rows)
    # Normalizar colunas
    data = [[md_inline(c) for c in (r + [""] * (max_cols - len(r)))] for r in rows]
    col_width = (A4[0] - 4 * cm) / max_cols
    tbl = Table(data, colWidths=[col_width] * max_cols)
    tbl.setStyle(TableStyle([
        ("BACKGROUND",    (0, 0), (-1,  0), DIO_PURPLE),
        ("TEXTCOLOR",     (0, 0), (-1,  0), colors.white),
        ("FONTNAME",      (0, 0), (-1,  0), "Helvetica-Bold"),
        ("FONTSIZE",      (0, 0), (-1, -1), 9),
        ("ROWBACKGROUNDS",(0, 1), (-1, -1), [colors.white, DIO_LIGHT]),
        ("GRID",          (0, 0), (-1, -1), 0.5, colors.HexColor("#D1D5DB")),
        ("VALIGN",        (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING",   (0, 0), (-1, -1), 6),
        ("RIGHTPADDING",  (0, 0), (-1, -1), 6),
        ("TOPPADDING",    (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    elements.append(tbl)
    elements.append(Spacer(1, 8))

def generate_pdf(content, output_path, title="DIO Agent — Documento"):
    styles = build_styles()
    doc = SimpleDocTemplate(
        output_path,
        pagesize=A4,
        leftMargin=2*cm, rightMargin=2*cm,
        topMargin=2.5*cm, bottomMargin=2*cm,
        title=title,
        author="DIO Agent",
    )

    story = []

    # Cabeçalho DIO
    story.append(Paragraph("🤖 DIO Agent", styles["subtitle"]))
    story.append(Paragraph(title, styles["title"]))
    story.append(HRFlowable(width="100%", thickness=2, color=DIO_PURPLE, spaceAfter=12))

    # Conteúdo
    story.extend(parse_markdown(content, styles))

    # Rodapé simples
    story.append(Spacer(1, 20))
    story.append(HRFlowable(width="100%", thickness=0.5, color=DIO_GRAY))
    story.append(Paragraph("Gerado pelo DIO Agent · dio.me", styles["note"]))

    doc.build(story)
    return output_path


def main():
    parser = argparse.ArgumentParser(description="DIO Agent — Gera PDF a partir de Markdown")
    parser.add_argument("--input",  "-i", help="Arquivo .md de entrada")
    parser.add_argument("--text",   "-t", help="Texto markdown direto (alternativa ao --input)")
    parser.add_argument("--output", "-o", required=True, help="Arquivo .pdf de saída")
    parser.add_argument("--title",        default="DIO Agent — Documento", help="Título do documento")
    args = parser.parse_args()

    if args.input:
        with open(args.input, encoding="utf-8") as f:
            content = f.read()
    elif args.text:
        content = args.text
    else:
        parser.error("Informe --input (arquivo .md) ou --text (string markdown).")

    output = os.path.abspath(args.output)
    generate_pdf(content, output, title=args.title)
    print(f"✅ PDF gerado: {output}")


if __name__ == "__main__":
    main()
