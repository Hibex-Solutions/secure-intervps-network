# Design

## Context

O repositório tem só a configuração do OpenSpec, as skills do Claude Code e a visão aprovada
(`docs/product/vision.md`). Motivação e escopo estão em `proposal.md`. Restrições que moldam
esta mudança, todas já decididas na visão:

- textos em pt-BR, nomes de arquivos e pastas em inglês (D4);
- código em Apache-2.0, documentação em CC BY 4.0, `vendor/hibex/` com licença própria (D15, D18);
- `AGENTS.md` como fonte das instruções; `CLAUDE.md` só inclui (visão §17);
- a norma vive em `docs/standards/`, as specs referenciam IDs `SIVN-*` (D12);
- o repositório é público, mas ainda não tem remoto no GitHub.

## Goals / Non-Goals

**Goals:**

- Quem chega pelo GitHub entende o que é o projeto, em que estado está e como contribuir.
- Um agente de IA que abre o repositório encontra no `AGENTS.md` tudo o que precisa para
  trabalhar sem violar as convenções.
- Cada decisão da visão tem uma ADR com contexto e alternativas, citável por número.
- As próximas mudanças encontram as pastas e as convenções prontas.

**Non-Goals:**

- Escrever a norma, o ferramental, o instalador, os runbooks ou o site.
- Criar workflows de CI: cada mudança que trouxer algo verificável traz o seu workflow.
- Adotar o design system (`vendor/hibex/`): fica para a mudança do site.
- Configurar o GitHub (remoto, proteções, topics): é feito à mão pelo mantenedor.

## Decisions

### 1. Formato das ADRs

Uma ADR por arquivo em `docs/adrs/NNNN-titulo-em-kebab-case.md`, numeração sequencial de quatro
dígitos, índice em `docs/adrs/README.md` e modelo em `docs/adrs/template.md`. Cada ADR tem:
**Situação** (proposta, aceita, substituída por NNNN), **Data**, **Contexto**, **Decisão**,
**Alternativas consideradas**, **Consequências** e **Referências** (seção da visão, IDs da
norma, outras ADRs).

- *Por quê:* é o formato do design system da Hibex (ADR-0001 de lá), que a equipe já conhece,
  e é próximo do MADR, conhecido fora da Hibex.
- *Alternativas:* MADR completo (mais campos do que precisamos agora); decisões só dentro da
  visão (não dá para citar nem substituir uma decisão isolada).
- A visão continua sendo o resumo; quando uma ADR refinar uma decisão, a ADR vale mais
  (visão, introdução).

### 2. Conjunto inicial de ADRs

As 27 decisões da visão viram 19 ADRs, agrupadas por tema para que cada uma tenha um contexto
coerente:

| ADR | Tema | Decisões da visão |
|---|---|---|
| 0001 | Registrar decisões como ADR | (esta mudança) |
| 0002 | Idioma: textos em pt-BR, nomes em inglês | D4 |
| 0003 | Desenvolvimento conduzido por especificações (OpenSpec) e assistido por IA; `AGENTS.md` como fonte | visão §17 |
| 0004 | Norma × especificações: IDs `SIVN-*`, RFC 2119 em pt-BR | D12 |
| 0005 | Licenças: Apache-2.0, CC BY 4.0 e `vendor/hibex/` | D15, D18 |
| 0006 | Versão semver única e distribuição por releases imutáveis | D10, D8 |
| 0007 | Ubuntu Server 26.04 LTS como sistema dos nós | visão §7 |
| 0008 | WireGuard em malha completa, sem hub, interface `sivn0` | D1, parte de D21 |
| 0009 | Endereçamento: papel no terceiro octeto, base configurável | D21 |
| 0010 | Um papel por nó e mínimo de 3 VPS | D22 |
| 0011 | Firewall: UFW + travas na `DOCKER-USER`; portas de banco por serviço e túnel SSH | visão §8.5, D23 |
| 0012 | Docker e Kamal como execução e deploy | visão §7 |
| 0013 | Usuários: `admin-user`, `admin-<nome>`, `deploy-user`, `backup-user` | D24 |
| 0014 | Ferramental em Python 3 (biblioteca padrão) e definição única em TOML | D2, D3 |
| 0015 | Nomes: `hibex-sivn` no sistema, `sivn` na norma; caminhos FHS | D25 |
| 0016 | Estações: Linux e macOS; Windows só via WSL2, com WireGuard dentro | D9, D20 |
| 0017 | Backup: pull centralizado, retenção, restic com só-acréscimo, destino agnóstico | D6, D16, D26 |
| 0018 | Repositório de infraestrutura do usuário, recomendado privado | D7, D13 |
| 0019 | Site: design system Hibex (Noite), gerador próprio, versões por ref, GitHub Pages | D11, D14, D17, D19, D27 |

- Todas nascem **aceitas**, com a data de 2026-12-06 (quando a visão foi aprovada).
- Decisões que dependem de validação (por exemplo, a cadeia `DOCKER-USER` no Ubuntu 26.04 ou o
  WireGuard no WSL2) registram o ponto a validar nas Consequências, apontando para a seção 20
  da visão.
- *Alternativa descartada:* uma ADR por decisão D1–D27 (27 arquivos curtos, vários com o mesmo
  contexto repetido).

### 3. Documentos de comunidade

- **`README.md`**: nome, subtítulo, a frase da visão, o estado atual (pré-1.0, só documentação),
  links para a visão, ADRs e contribuição, e as licenças. Sem promessas de comandos que ainda
  não existem.
- **`CODE_OF_CONDUCT.md`**: Contributor Covenant 2.1, na tradução oficial em pt-BR, com o
  contato da Hibex para denúncias.
- **`SECURITY.md`**: relatos pelo *private vulnerability reporting* do GitHub; nunca por issue
  pública. Declara que só a versão estável mais recente e a `main` recebem correções até a 1.0.
- **`CONTRIBUTING.md`**: fluxo por OpenSpec (toda mudança de comportamento ou da norma começa
  por uma proposta), branches a partir da `main`, pull requests, Conventional Commits com
  descrição em pt-BR, e as convenções de idioma e de licença das contribuições (código
  Apache-2.0, documentação CC BY 4.0, sem CLA, com *sign-off* opcional).
- **`SUPPORT.md`**: onde perguntar (GitHub Discussions, quando ativado) e o que não é suporte
  (o repositório de infraestrutura de cada equipe).
- **`CHANGELOG.md`**: formato Keep a Changelog, com a seção "Não lançado".

*Por quê Conventional Commits em pt-BR:* combina o prefixo padronizado (útil para gerar o
changelog) com a regra de idioma do projeto, como já faz o design system da Hibex.

### 4. Licenças em arquivos

- `LICENSE`: texto integral da Apache-2.0 (em inglês, como exige a licença).
- `docs/LICENSE`: aviso CC BY 4.0 com link para o texto oficial, valendo para `docs/`.
- `NOTICE`: copyright da Hibex Solutions, a divisão código × documentação, e a exceção de
  `vendor/hibex/` (todos os direitos reservados; marca Hibex; fontes OFL e ícones ISC com as
  licenças originais) já declarada, para quando a pasta chegar.

*Alternativa descartada:* um único `LICENSE` com as duas licenças (ferramentas de detecção de
licença do GitHub deixam de reconhecer a Apache-2.0).

### 5. `AGENTS.md` e `CLAUDE.md`

`AGENTS.md` traz: o que é o projeto (com link para a visão), as convenções de idioma, onde
cada tipo de conteúdo fica, a regra norma × specs, o fluxo OpenSpec, as decisões que não podem
ser contrariadas sem nova ADR, o que nunca entra no repositório (segredos, chaves privadas) e
as regras de commit. `CLAUDE.md` contém apenas `@AGENTS.md`.

*Por quê:* `AGENTS.md` é lido por vários agentes; manter um só texto evita divergência.

### 6. Estrutura de pastas

Criadas agora, cada uma com um `README.md` que diz o propósito e o que entra nela:
`docs/adrs/`, `docs/standards/`, `docs/guides/`, `docs/runbooks/`. `eng/README.md` descreve a
organização planejada de `eng/` (visão §17), sem criar subpastas vazias.

*Por quê:* `.gitkeep` não explica nada; um `README.md` curto orienta pessoas e agentes e, mais
tarde, vira a página índice da seção no site (visão §16). `docs/design-system/` e
`docs/assets/diagrams/` ficam para a mudança do site, que é quem as preenche.

### 7. Higiene do repositório

- `.editorconfig`: UTF-8, LF, indentação de 2 espaços (4 em Python), linha final.
- `.gitattributes`: `* text=auto eol=lf`; `*.sh` sempre LF.
- `.gitignore`: chaves e segredos (`*.key`, `*.pem`, `.env*`, `.kamal/secrets*`), artefatos de
  Python e do site gerado, arquivos de editor e de sistema.

### 8. Templates do GitHub

- `.github/ISSUE_TEMPLATE/`: formulários (YAML) para **erro**, **proposta de mudança na
  norma ou no produto** e **documentação**; `config.yml` desliga issues em branco e aponta
  vulnerabilidades para o `SECURITY.md`.
- `.github/PULL_REQUEST_TEMPLATE.md`: mudança do OpenSpec relacionada, ADRs e IDs da norma
  afetados, checklist de idioma e de segredos.
- `.github/CODEOWNERS`: o mantenedor como dono de tudo, por enquanto.

### 9. Contexto do OpenSpec

`openspec/config.yaml` ganha `context` com o que um agente não deduz lendo o código
(idioma, norma × specs, onde fica cada coisa) e `rules` por artefato (por exemplo: propostas
citam as decisões da visão afetadas; specs referenciam IDs `SIVN-*` em vez de repetir regras).

### 10. Configuração do GitHub como roteiro

`docs/guides/maintainers/github-repository.md` lista o que o mantenedor faz à mão: criar o
repositório na organização, descrição e topics (visão §17), proteção da `main`, *private
vulnerability reporting*, Discussions e o domínio do Pages (quando o site existir).

## Risks / Trade-offs

- [ADRs escritas de uma vez, a partir de uma conversa] → cada ADR cita a seção da visão de
  origem; o mantenedor revisa todas antes do commit.
- [Decisões ainda não validadas em máquina real registradas como aceitas] → as Consequências
  de cada uma apontam o spike pendente; se o spike contrariar, a ADR é substituída por outra.
- [`NOTICE` cita `vendor/hibex/` antes de a pasta existir] → o texto diz "quando presente";
  a mudança do site confere o texto ao trazer a pasta.
- [Contato de conduta e segurança dependem de endereços da Hibex] → usar o endereço
  institucional que o mantenedor indicar; até lá, só o canal privado do GitHub.

## Migration Plan

Não se aplica: só arquivos novos e o `config.yaml`. O mantenedor revisa, commita e, quando
criar o remoto, segue o roteiro do GitHub.

## Open Questions

- Endereço de e-mail para denúncias do código de conduta e para segurança (pode entrar depois
  sem mudar a estrutura).
