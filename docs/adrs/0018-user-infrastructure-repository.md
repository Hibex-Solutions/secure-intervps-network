# ADR-0018 — O repositório de infraestrutura do usuário e o ciclo de vida da rede

- **Situação:** aceita
- **Data:** 2026-12-06
- **Decisões da visão:** D7 e D13 (seções 12 e 14 de [`docs/product/vision.md`](../product/vision.md))

## Contexto

Cada equipe que adota o SIVN precisa guardar a definição da sua rede, a versão do padrão em
uso e o histórico do que mudou. A rede também muda com o tempo: nós entram e saem, pessoas
entram e saem, máquinas precisam ser substituídas, o padrão ganha versões novas.

## Decisão

1. Cada equipe mantém um **repositório Git de infraestrutura** com o `sivn-network.toml`, o
   `sivn.lock` (versão exata do SIVN e checksums), a ferramenta da versão do lock em
   `.hibex-sivn/` e um registro de operações em `docs/`.
2. **Chaves públicas ficam no repositório**; chave pública não é segredo.
3. **Nunca vão para o repositório:** chaves privadas, senhas de cifragem de backup, credenciais
   de registry e outros segredos. Ficam no cofre da equipe ou nos mecanismos de segredo do
   Kamal. O `.gitignore` gerado bloqueia os padrões conhecidos.
4. A norma **recomenda que o repositório nunca seja público**: o arquivo revela IPs públicos e
   a topologia da rede. A decisão e a responsabilidade são da equipe que adota o SIVN, e a
   documentação deixa isso explícito.
5. **Runbooks de ciclo de vida** acompanham a norma, cada um com pré-requisitos, passos e
   verificação: adicionar nó, remover nó, entrada de operador, saída de operador, substituir
   nó (recuperação de desastre) e atualizar a versão do SIVN.
6. **Remover um nó db exige**, antes, um backup final puxado pelo nó backup, com `.sha256`
   conferido e idade dentro do limite; a restauração de teste é recomendada.
7. O `apply` **converge** os nós para o arquivo: remove peers, operadores e regras que não
   estão nele. Contas de administrador só são removidas com confirmação explícita.

## Alternativas consideradas

- **Guardar a definição só no nó backup**: o nó vira fonte da verdade e ponto único de perda.
- **Gerar chaves privadas na estação e copiar para os nós**: chaves privadas passariam por mais
  máquinas e canais.
- **Exigir repositório privado**: o padrão não tem como verificar nem impor isso.

## Consequências

- Depois do dia 1, a definição atualizada é levada aos nós pelo runbook, pela VPN. Automatizar
  a distribuição a partir da estação é uma evolução possível, fora da v1.
- O instalador cria a estrutura do repositório e o `.gitignore`.

## Referências

- [ADR-0006](0006-versioning-and-distribution.md) — versões e `sivn.lock`
- [ADR-0017](0017-backup.md) — backup
