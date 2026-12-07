# Como contribuir

Obrigado pelo interesse no Secure Inter-VPS Network (SIVN). Este guia explica como o projeto
trabalha e o que esperamos de uma contribuição. Ao participar, você concorda com o
[código de conduta](CODE_OF_CONDUCT.md).

## Antes de começar

- Leia a [visão do produto](docs/product/vision.md) e as [decisões (ADRs)](docs/adrs/README.md).
  Muitas perguntas ("por que não Kubernetes?", "por que não um hub de VPN?") já têm resposta
  registrada.
- **Vulnerabilidades não são issues.** Siga o [`SECURITY.md`](SECURITY.md).
- Dúvidas de uso vão para o canal descrito no [`SUPPORT.md`](SUPPORT.md).

## Como o trabalho é feito

O projeto é **conduzido por especificações** com o
[OpenSpec](https://github.com/Fission-AI/OpenSpec) e **assistido por IA**
([ADR-0003](docs/adrs/0003-spec-driven-ai-assisted-development.md)).

1. **Abra uma issue** descrevendo o problema ou a proposta, usando um dos formulários.
2. **Mudanças de comportamento, da norma ou de convenção começam por uma mudança do OpenSpec**
   em `openspec/changes/<nome>/`: proposta, design, especificações (quando há comportamento) e
   tarefas. A proposta é revisada antes da implementação.
3. **Uma decisão com alternativas reais vira ADR** em `docs/adrs/`, a partir do
   [modelo](docs/adrs/template.md). Para contrariar uma ADR aceita, proponha uma ADR que a
   substitua.
4. **Regras da norma são escritas uma única vez**, em `docs/standards/`, com ID `SIVN-*`. As
   especificações do OpenSpec citam o ID e não repetem o texto
   ([ADR-0004](docs/adrs/0004-standard-and-specs.md)).
5. Correções pequenas (erros de digitação, links quebrados) podem ir direto para um pull
   request.

## Código: testes e lint

O código fica em `eng/` e segue a [ADR-0025](docs/adrs/0025-engineering-conventions.md). O
ferramental só usa a biblioteca padrão do Python 3.11 ou mais recente; para rodar os testes, não
é preciso instalar nada. A partir da raiz do repositório:

```sh
python3 -m unittest discover -s eng/tests -t eng
```

A formatação e o lint usam o [ruff](https://docs.astral.sh/ruff/), na versão fixada no
`pyproject.toml` (por exemplo, `pipx install ruff==<versão>` ou `uvx ruff@<versão>`):

```sh
ruff format           # formata
ruff check            # lint
```

A CI (GitHub Actions) roda o lint e os testes em todas as versões do Python suportadas, em todo
pull request. Escreva os testes junto com o código, um para cada cenário da especificação.

## Branches e pull requests

- Crie uma branch a partir da `main` com um nome curto em inglês, por exemplo
  `docs/fix-runbook-links` ou `feat/diagnose-firewall`.
- A `main` é a próxima versão em desenvolvimento; ninguém faz push direto nela.
- Abra o pull request usando o modelo, ligando a mudança do OpenSpec, as ADRs e os IDs da norma
  afetados.
- Mantenha o pull request focado: uma mudança do OpenSpec por pull request.

## Mensagens de commit

[Conventional Commits](https://www.conventionalcommits.org/pt-br/v1.0.0/), com o tipo em inglês
e a descrição em pt-BR:

```
docs(adrs): registra a decisão sobre o backend de firewall do Docker
feat(diagnose): verifica as travas da cadeia DOCKER-USER
fix(install): confere o .sha256 antes de extrair o pacote
```

Tipos usados: `feat`, `fix`, `docs`, `refactor`, `test`, `build`, `ci`, `chore`. Mudança
incompatível leva `!` depois do tipo e uma linha `BREAKING CHANGE:` no corpo.

## Idioma

- **Textos em português do Brasil**: documentação, norma, ADRs, issues, pull requests e
  descrições de commit.
- **Nomes em inglês**: arquivos, pastas, identificadores no código, chaves do
  `sivn-network.toml`, comandos e opções.

Detalhes na [ADR-0002](docs/adrs/0002-language.md).

## Nunca envie

- Chaves privadas, senhas, tokens, credenciais de registry ou de backup.
- O `sivn-network.toml` real da sua rede, IPs públicos de servidores reais ou dados pessoais.

Use valores de exemplo (por exemplo, os endereços de documentação `203.0.113.0/24`).

## Licença das contribuições

Contribuições entram sob a licença da parte do repositório que alteram: **Apache-2.0** para
código e **CC BY 4.0** para `docs/` (veja o [`NOTICE`](NOTICE)). Não há CLA. O *sign-off*
(`git commit -s`) é bem-vindo, mas opcional.

## Trabalhando com agentes de IA

Se você usa um agente de IA, ele deve seguir o [`AGENTS.md`](AGENTS.md). Você continua
responsável por revisar tudo o que ele produzir antes de abrir o pull request.
