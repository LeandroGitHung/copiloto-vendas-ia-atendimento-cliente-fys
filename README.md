# 🥤 Copiloto de Vendas com IA: Inspiração FYS

> Um repo pequeno para uma ideia grande: usar uma live como base de conhecimento para pensar soluções de IA aplicadas a vendas. Sem complicar. Sem reunião de 3 horas que podia ser um prompt.

Este repositório apoia o Desafio de Projeto Final **Copiloto de Vendas com IA para Atendimento ao Cliente**.

Ele **não entrega uma solução pronta** e também **não substitui o DIO Agent**. A proposta é oferecer um contexto real da **FYS**, marca de refrigerantes do grupo **HEINEKEN**, para inspirar diferentes projetos finais a partir da live [FYS: Por Dentro da Marca, Desafios e Ideias para o Projeto Final](https://web.dio.me/lives/fys-por-dentro-da-marca-desafios-e-ideias-para-o-projeto-final?back=/track/heineken-inteligencia-artificial-aplicada-vendas).

A FYS tem uma comunicação leve, bem-humorada e um pouco ácida. Ela não tenta parecer perfeita, não força pose de marca número 1 e brinca com a própria posição no mercado. Esse tom pode inspirar projetos mais criativos, humanos e menos robóticos.

---

## 💡 A Sacada

Uma IA responde melhor quando tem contexto.

Aqui, o contexto vem de uma live. Pessoas da FYS explicaram a marca, comentaram desafios de vendas, falaram sobre canais, consumidores, pontos de venda e deram várias pistas que podem virar projeto.

A transcrição da live está em:

```text
knowledge/transcricao-live-fys.txt
```

Ou seja: a live virou uma **base de conhecimento**.

A partir dela, você pode criar um chatbot, copiloto, agente, simulador, análise simples, gerador de mensagens ou qualquer outra solução com IA voltada a vendas e atendimento.

---

## 🎯 Escolha Seu Desafio

Você não precisa resolver tudo. Escolha um recorte simples, explique bem a dor e mostre como a IA pode ajudar.

### 1. Quem é FYS mesmo?

Muita gente ainda não conhece a marca ou não sabe que ela faz parte do grupo **HEINEKEN**.

Ideias:

- Chatbot que apresenta a marca de forma simples;
- Agente que responde dúvidas sobre FYS;
- Gerador de mensagens para explicar a marca sem parecer propaganda chata.

### 2. Me dá uma chance aí

A FYS quer que mais pessoas experimentem o produto. Antes de virar preferência, precisa virar curiosidade.

Ideias:

- Copiloto que sugere argumentos para incentivar experimentação;
- Simulador de abordagem para primeira compra;
- Gerador de campanhas simples para degustação.

### 3. Cadê a FYS na padaria?

Padarias são um canal importante, mas nem sempre recebem a atenção que merecem.

Ideias:

- Agente para priorizar padarias com maior potencial;
- Checklist inteligente para avaliar um ponto de venda;
- Copiloto que sugere próximos passos para ativar uma padaria.

### 4. O vendedor não tem oito braços

A força de vendas precisa escolher onde atuar. A IA pode ajudar a organizar oportunidades e sugerir abordagens.

Ideias:

- Copiloto para preparar argumentos de venda;
- Gerador de mensagens para WhatsApp comercial;
- Agente que sugere abordagem com base no perfil do cliente.

### 5. Produto escondido não performa milagre

Se o consumidor não vê, não lembra. Se não lembra, não pede. Simples assim.

Ideias:

- IA que sugere ações de visibilidade no ponto de venda;
- Checklist de exposição para balcão, geladeira ou cardápio;
- Gerador de ideias de ativação com baixo custo.

### 6. Objeções de balcão

Toda venda tem resistência: preço, marca desconhecida, hábito do cliente, espaço na geladeira ou medo de o produto não girar.

Ideias:

- Agente que responde objeções comuns;
- Simulador de conversa entre vendedor e dono de padaria;
- Base de perguntas e respostas para treinamento comercial.

### 7. O tom FYS sem virar tiozão do pavê

A FYS usa humor, leveza e autoironia. Mas existe uma linha entre ser divertido e forçar a amizade.

Ideias:

- Assistente para revisar mensagens no tom da marca;
- Gerador de respostas comerciais com humor leve;
- Comparador entre mensagem formal, informal e “modo FYS”.

### 8. Dados públicos também jogam

Além da transcrição, você pode usar dados públicos sobre regiões, comércios, consumo ou comportamento do público.

Ideias:

- Análise simples para priorizar bairros ou regiões;
- Ranking de oportunidades por tipo de ponto de venda;
- Agente que combina contexto da live com dados públicos.

---

## 🤖 DIO Agent Integrado

Este repositório já traz o [DIO Agent](https://github.com/digitalinnovationone/dio-agent) integrado diretamente ao contexto da **FYS** para acompanhar você como mentor na construção do seu projeto final — no Google Antigravity, Claude Code ou qualquer harness compatível com `AGENTS.md`.

Ele reúne a base de conhecimento da live, a skill da marca (`fys-brand`) e as skills de mentoria da DIO (`study-plan`, `unblock-challenge`, `explain-concept`, `web-search`, `portfolio-review`, `ai-builder-path` e `generate-pdf`).

### Prompt para começar

Abra esta pasta no seu harness e envie:

```text
Oi, DIO Agent! Estou fazendo o desafio "Copiloto de Vendas com IA para Atendimento ao Cliente"
com o contexto da FYS aqui no repositório.

Pode me ajudar a escolher uma ideia simples para o meu projeto?

Quero entender qual desafio posso explorar, como a IA poderia ajudar
e o que eu posso colocar no README da minha entrega.

Me guie passo a passo, sem fazer o projeto inteiro por mim.
```

---

## 🗂️ Estrutura do Repositório

```text
copiloto-vendas-ia-atendimento-cliente-fys/
├── README.md
├── AGENTS.md                        # Instruções unificadas (DIO Agent + contexto FYS)
├── CLAUDE.md                        # Importa AGENTS.md para o Claude Code
├── .gitignore
├── agent/
│   ├── persona.md                   # Personalidade e tom de mentoria do DIO Agent
│   └── knowledge/
│       ├── dio-platform.md          # Contexto sobre a plataforma DIO e Carreiras
│       └── learning-experiences.md  # Formatos educacionais da DIO
├── docs/
│   ├── glossary.md                  # Glossário de termos de IA e agentes
│   └── youcom-mcp.md                # Guia opcional de busca web via MCP
├── knowledge/
│   └── transcricao-live-fys.txt     # Transcrição da live FYS
└── .agents/
    └── skills/
        ├── README.md
        ├── fys-brand/               # Base da marca FYS, produtos e FYSologia
        ├── study-plan/              # Organização de planos de estudo
        ├── unblock-challenge/       # Dicas graduais para destravar desafios
        ├── explain-concept/         # Explicações didáticas passo a passo
        ├── web-search/              # Pesquisa web fundamentada em fontes
        ├── portfolio-review/        # Feedback de portfólio e GitHub
        ├── ai-builder-path/         # Orientação na Carreira AI Builder
        └── generate-pdf/            # Exportação de conteúdos para PDF
```

- O `README.md` explica o desafio da FYS, a estrutura e como começar;
- O `AGENTS.md` unifica o papel do DIO Agent com o contexto e as regras da FYS;
- O `CLAUDE.md` funciona como atalho para o `AGENTS.md`;
- A pasta `agent/` guarda a persona e o conhecimento sobre a DIO;
- A pasta `docs/` traz o glossário e a configuração opcional do MCP do You.com;
- A pasta `knowledge/` guarda a transcrição da live da FYS;
- A pasta `.agents/skills/` reúne as 8 skills carregadas sob demanda pelo agente.

---

## ✅ O Que Entregar no Projeto Final

No seu próprio repositório, explique:

- Qual desafio você escolheu;
- Quem usaria sua solução;
- Qual problema ela resolve;
- Como a IA ajuda;
- Qual base de conhecimento foi usada;
- Um exemplo de conversa, resposta ou análise;
- Possíveis melhorias futuras.

Você não precisa criar uma aplicação completa. Pode entregar um protótipo, prompt, agente, simulação ou documentação bem organizada.

O importante é mostrar que você entendeu o problema e usou IA para propor algo útil.

Bons estudos e bora tirar a FYS do modo “quem?” para o modo “ah, essa eu conheço” 🚀

---

## ✅ O Que Foi Entregue no Projeto Final

O meu projeto é um chatbot de dúvidas da FYS criado para ajudar Vendedor e Clientes as duvidas com FYS. Na hora de montar as instruções da IA, o detalhe mais importante que eu percebi foi é necessário uma base para que a mesma saiba o que responder, então montei uma skill baseado no site da FYS!
