# AGENTS.md

Instruções para agentes de IA que trabalham neste repositório. Pessoas também podem ler: é o
resumo das regras do projeto.

## O projeto

**Secure Inter-VPS Network (SIVN)**: um padrão aberto, verificável e independente de provedor
para pôr **software web** no ar em algumas VPS ligadas por uma rede privada segura (Ubuntu
Server 26.04, WireGuard em malha, UFW, Docker, Kamal), com o ferramental `hibex-sivn`, que
diagnostica e aplica o padrão, e um site com a documentação versionada. Feito para equipes e
infraestruturas **pequenas**: quando simplicidade e escala entram em conflito, o SIVN escolhe a
simplicidade ([ADR-0023](docs/adrs/0023-web-focus-and-small-scale.md)). Não proponha mudanças
que ampliem a escala ou o tipo de serviço sem uma ADR nova.

Comece pela [visão do produto](docs/product/vision.md) e pelo
[índice de ADRs](docs/adrs/README.md). Estado atual: pré-1.0; há a norma 0.1.0 (ainda não
publicada) e o primeiro código: o comando `validate` do `hibex-sivn`, em `eng/`.

## Idioma ([ADR-0002](docs/adrs/0002-language.md))

- **Textos em português do Brasil**: documentação, norma, ADRs, artefatos do OpenSpec,
  descrições de commit, issues e pull requests, mensagens do ferramental para o usuário.
- **Nomes em inglês**: arquivos, pastas, identificadores no código, chaves do
  `sivn-network.toml`, comandos e opções do CLI.

## Onde fica cada coisa

| Caminho | Conteúdo |
|---|---|
| `docs/product/vision.md` | Visão do produto e registro resumido das decisões |
| `docs/adrs/` | Decisões, uma por arquivo, com índice em `README.md` |
| `docs/standards/` | **A norma**: regras com ID `SIVN-<ÁREA>-<NNN>` |
| `docs/guides/` | Conceitos, quickstart e guias de mantenedores |
| `docs/runbooks/` | Procedimentos operacionais com pré-requisitos, passos e verificação |
| `eng/` | Tudo o que é executável: CLI, instalador, templates, esquemas, diagramas, gerador do site |
| `openspec/` | Especificações (`specs/`) e mudanças (`changes/`) do OpenSpec |
| `vendor/hibex/` | Cópia do design system da Hibex (quando presente). **Nunca edite à mão** |

## Norma × especificações ([ADR-0004](docs/adrs/0004-standard-and-specs.md))

- Uma regra da norma é escrita **uma única vez**, em `docs/standards/`, com ID estável. As
  áreas são `STACK`, `BASE`, `ROLE`, `ADDR`, `WG`, `USR`, `FW` e `BKP`, uma por arquivo.
- Cada regra é de **contrato** (nome ou caminho literal) ou de **resultado** (efeito
  observável, sem prescrever o mecanismo), e segue a anatomia da
  [ADR-0021](docs/adrs/0021-standard-format.md): título só com o ID e metadados. Não escreva
  mecanismo (`iptables`, `AllowedIPs`, `sshd_config`...) no texto de uma regra de resultado;
  ele vai em notas, nas especificações ou nos guias.
- Especificações do OpenSpec **citam o ID** e não repetem o texto da regra.
- IDs nunca são reaproveitados.
- Ao criar, alterar ou retirar uma regra, revise o
  [mapeamento de controles ISO](docs/guides/iso-controls.md). O SIVN **apoia** controles da
  ISO/IEC 27001; nunca escreva que ele, ou quem o adota, é conforme ou certificado, e não copie
  o texto da ISO ([ADR-0026](docs/adrs/0026-iso-controls-mapping.md)).
- Termos normativos em maiúsculas: **DEVE**, **NÃO DEVE**, **DEVERIA**, **NÃO DEVERIA**,
  **PODE**.

## Fluxo de trabalho ([ADR-0003](docs/adrs/0003-spec-driven-ai-assisted-development.md))

- Mudanças de comportamento, da norma ou de convenção começam por uma mudança do OpenSpec
  (skills `openspec-*`). Não implemente sem tarefas aprovadas.
- Correções pequenas de texto e de links não precisam de mudança.
- Use sempre o CLI (`openspec new change`) para criar mudanças; nunca crie a pasta à mão.
- **A IA escreve; pessoas decidem.** Não faça merge, não crie tags, não publique releases e não
  aceite ADRs sem pedido explícito do mantenedor.

## Decisões protegidas

As ADRs aceitas valem até serem substituídas por outra ADR. Não contrarie uma delas no código
ou na documentação; se a tarefa exigir isso, pare e proponha uma ADR nova. As mais citadas:

- malha WireGuard completa, sem hub, interface `sivn0` ([0008](docs/adrs/0008-wireguard-full-mesh.md));
- papel no terceiro octeto: `10.50.1.x` web, `10.50.2.x` db, `10.50.3.x` backup; operadores em
  `172.16.x` ([0009](docs/adrs/0009-addressing.md));
- um papel por nó, mínimo de 3 VPS ([0010](docs/adrs/0010-one-role-per-node.md));
- usuários `admin-user`, `admin-<nome>`, `deploy-user`, `backup-user`
  ([0013](docs/adrs/0013-users-and-access.md));
- Python 3 só com a biblioteca padrão nos nós; definição única em `sivn-network.toml`
  ([0014](docs/adrs/0014-python-and-toml.md));
- `hibex-sivn` para o que se instala numa máquina, `sivn` para o vocabulário da norma
  ([0015](docs/adrs/0015-naming-and-paths.md));
- estações Linux e macOS; Windows só via WSL2 ([0016](docs/adrs/0016-operator-workstations.md)).

## Código ([ADR-0025](docs/adrs/0025-engineering-conventions.md))

- Python 3.11 ou mais recente, **só a biblioteca padrão** no ferramental; anotações de tipo em
  todo o código.
- Testes com `unittest`, um por cenário das especificações:
  `python3 -m unittest discover -s eng/tests -t eng`.
- Formatação e lint com o ruff, na versão do `pyproject.toml`: `ruff format` e `ruff check`.
- A estrutura do `sivn-network.toml` está em `eng/schemas/sivn-network.schema.json`; as regras
  da norma, em `eng/hibex_sivn/rules/`, uma função por ID
  ([ADR-0024](docs/adrs/0024-definition-file-validation.md)).

## Segurança e segredos

- **Nunca** escreva no repositório chaves privadas, senhas, tokens ou credenciais, nem em
  exemplos. Use marcadores (`<CHAVE_PUBLICA>`) e os endereços de documentação
  (`203.0.113.0/24`, `198.51.100.0/24`, `192.0.2.0/24`).
- Não inclua dados pessoais além dos que já estão no repositório.
- Ao escrever comandos para servidores, prefira passos que possam ser verificados antes de
  irreversíveis (por exemplo, testar o SSH pela VPN antes de fechar o SSH público).

## Commits

[Conventional Commits](https://www.conventionalcommits.org/pt-br/v1.0.0/) com o tipo em inglês
e a descrição em pt-BR, por exemplo `docs(adrs): registra a decisão sobre ...`. Detalhes no
[`CONTRIBUTING.md`](CONTRIBUTING.md). Faça commit só quando o mantenedor pedir.
