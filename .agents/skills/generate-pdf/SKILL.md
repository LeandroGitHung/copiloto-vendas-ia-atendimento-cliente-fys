---
name: generate-pdf
description: Use quando o estudante pedir para gerar ou exportar um PDF de qualquer conteúdo — plano de estudos, resumo, mapa de carreira ou qualquer artifact criado na conversa. Gera o PDF com o script Python incluso na skill.
---

# Skill: Gerar PDF

Converte conteúdo (plano de estudos, resumo, mapa de carreira, etc.) em um arquivo PDF pronto para salvar ou imprimir.

## Quando usar

O estudante pediu para:
- Exportar ou salvar um conteúdo como PDF
- Imprimir um plano de estudos, resumo ou mapa de carreira
- Gerar um PDF de qualquer artifact criado na conversa

## Dependência

Esta skill usa o script `.agents/skills/generate-pdf/scripts/generate_pdf.py`, que depende da biblioteca **reportlab**. Antes de rodar, verifique se ela está instalada:

```bash
python3 -c "import reportlab" 2>&1
```

Se não estiver, instale com:

```bash
pip3 install reportlab
```

O script cuida disso automaticamente se a flag `--auto-install` for passada.

## Processo

### 1. Identifique o conteúdo

Descubra o que o estudante quer no PDF. Pode ser:
- Um artifact já criado na conversa (plano de estudos, mapa de carreira)
- Um conteúdo novo a ser gerado agora

### 2. Prepare o conteúdo em markdown

Organize o conteúdo como texto estruturado em markdown. Salve-o em um arquivo `.md` temporário se necessário.

### 3. Chame o script de geração

Use o script da skill para gerar o PDF:

```bash
python3 .agents/skills/generate-pdf/scripts/generate_pdf.py \
  --input "caminho/do/arquivo.md" \
  --output "caminho/do/saida.pdf" \
  --title "Título do PDF"
```

Ou passando o conteúdo diretamente como string (para conteúdo curto):

```bash
python3 .agents/skills/generate-pdf/scripts/generate_pdf.py \
  --text "Conteúdo aqui" \
  --output "saida.pdf" \
  --title "Título"
```

### 4. Entregue o link para o arquivo

Após a geração, apresente ao estudante o link clicável para o arquivo PDF gerado.

### 5. Fallback

Se o script falhar (reportlab não puder ser instalado), oriente o estudante a:
1. Abrir o artifact HTML no navegador
2. Pressionar **⌘ + P** (Mac) ou **Ctrl + P** (Windows/Linux)
3. Selecionar **"Salvar como PDF"** em destino

## Lembre-se

- Sempre gere o PDF em um caminho acessível ao estudante (dentro do projeto ou no Desktop).
- Se o conteúdo vier de um artifact `.md`, leia-o antes de passar ao script.
- Nunca escreva scripts adicionais para baixar ou raspar páginas (regra 8 do `AGENTS.md`).
