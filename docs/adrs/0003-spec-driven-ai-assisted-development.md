# ADR-0003 — Desenvolvimento conduzido por especificações e assistido por IA

- **Situação:** aceita
- **Data:** 2026-12-06
- **Decisões da visão:** seção 17 de [`docs/product/vision.md`](../product/vision.md) (Desenvolvido com IA)

## Contexto

O projeto é desenvolvido com o auxílio de agentes de IA (Claude Code). Agentes produzem muito
rápido, e o risco é produzirem a coisa errada, ou a certa de um jeito que ninguém revisou. Um
padrão de segurança precisa de rastreabilidade: cada comportamento deve nascer de uma intenção
escrita e revisada por pessoas.

Diferentes agentes leem arquivos de instrução diferentes. O `AGENTS.md` é um formato aberto,
lido por várias ferramentas; o Claude Code lê o `CLAUDE.md` e aceita incluir outro arquivo.

## Decisão

1. **Toda mudança de comportamento, da norma ou de convenção começa como uma mudança do
   OpenSpec** (`openspec/changes/`): proposta, design, especificações (quando há
   comportamento) e tarefas, revisadas antes da implementação. Correções pequenas de texto e
   de links não precisam de mudança.
2. **As instruções para agentes ficam no `AGENTS.md`**, na raiz. O `CLAUDE.md` contém apenas
   `@AGENTS.md`. Instruções específicas de uma ferramenta só entram no arquivo dela quando não
   fizerem sentido para as outras.
3. **A IA escreve; pessoas decidem.** Aceitar ADRs, aprovar mudanças, fazer merge na `main`,
   criar tags e publicar releases são decisões do mantenedor.
4. As skills do OpenSpec ficam versionadas no projeto (`.agents/skills/` e
   `.claude/skills/`), para que toda a equipe use o mesmo fluxo.

## Alternativas consideradas

- **Sem processo de especificação**: rápido no começo, mas a norma e o ferramental
  divergiriam sem que ninguém percebesse.
- **Instruções só no `CLAUDE.md`**: prende o projeto a uma ferramenta e duplica texto quando
  outra for usada.
- **Skills do OpenSpec instaladas só por máquina**: cada pessoa poderia ter uma versão
  diferente do fluxo.

## Consequências

- O histórico de `openspec/changes/archive/` explica como e por que cada parte do produto foi
  construída.
- Contribuições externas também passam por proposta (ver `CONTRIBUTING.md`).
- Atualizar o OpenSpec exige rodar `openspec update` e commitar as skills.

## Referências

- [ADR-0004](0004-standard-and-specs.md) — norma × especificações
- <https://github.com/Fission-AI/OpenSpec>
- <https://agents.md>
