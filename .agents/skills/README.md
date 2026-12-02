# Skills do DIO Agent

## O que é uma skill

Uma **skill** é um guia passo a passo que ensina o agente a executar uma tarefa específica bem feita. Em vez de deixar o agente improvisar, a skill dá um processo claro a seguir.

Cada skill fica em uma pasta dentro de `.agents/skills/` com um arquivo `SKILL.md`, no formato do padrão aberto de skills para agentes. O harness descobre essas skills automaticamente e o `AGENTS.md` também mantém a tabela de referência delas.

## Como o agente usa as skills

O estudante não precisa "chamar" a skill. Basta conversar de forma natural. O agente identifica a necessidade e aplica a skill certa por trás dos panos.

Por exemplo, se o estudante diz "não sei por onde começar", o agente usa a skill de plano de estudos (`study-plan`), ou se pergunta sobre produtos e tom de voz da **FYS**, ativa a skill `fys-brand`.

A lista oficial de skills, com quando usar cada uma, fica na seção **Skills** do [`AGENTS.md`](../../AGENTS.md).

## Como criar uma nova skill

1. Crie uma pasta dentro de `.agents/skills/` com um nome curto em inglês ou hifenizado (ex.: `study-plan`, `fys-brand`).
2. Adicione um arquivo `SKILL.md` com o cabeçalho YAML (`name`, igual ao nome da pasta, e `description`, que diz quando usar a skill) e o processo passo a passo. Use as skills existentes como modelo.
3. Registre a skill na tabela da seção **Skills** do `AGENTS.md`, para qualquer harness compatível saber quando usá-la.

Mantenha a skill curta e direta. Ela é lida pelo agente a cada uso, então cada linha a mais custa tokens.
