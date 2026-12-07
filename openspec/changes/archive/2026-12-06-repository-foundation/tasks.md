# Tasks

## 1. Higiene do repositório

- [x] 1.1 Criar `.editorconfig`, `.gitattributes` e `.gitignore` conforme o design §7 e verificar com `git check-attr eol -- eng/install/install.sh` (retorna `lf`) e `git check-ignore` em `x.key`, `.env` e `.kamal/secrets` (todos ignorados)

## 2. Licenças

- [x] 2.1 Criar `LICENSE` com o texto integral da Apache-2.0 e verificar que o conteúdo é idêntico ao texto oficial (sem alterações além do ano e do titular no apêndice, se usado)
- [x] 2.2 Criar `docs/LICENSE` com o aviso CC BY 4.0 e o link para o texto oficial, e verificar que o aviso delimita o escopo a `docs/`
- [x] 2.3 Criar `NOTICE` com o copyright da Hibex Solutions, a divisão código × documentação e a exceção de `vendor/hibex/` (design §4), e verificar que cita as três licenças e a marca

## 3. ADRs

- [x] 3.1 Criar `docs/adrs/template.md` e a ADR-0001 (registrar decisões como ADR) no formato do design §1, e verificar que a ADR-0001 tem todas as seções do modelo
- [x] 3.2 Escrever as ADRs 0002 a 0006 (idioma, OpenSpec e IA, norma × specs, licenças, versões e distribuição) e verificar que cada uma cita as decisões da visão de origem e tem alternativas consideradas
- [x] 3.3 Escrever as ADRs 0007 a 0013 (Ubuntu, malha WireGuard, endereçamento, papéis, firewall, Docker e Kamal, usuários) e verificar que as que dependem de validação apontam o spike nas Consequências
- [x] 3.4 Escrever as ADRs 0014 a 0019 (Python e TOML, nomes e caminhos, estações, backup, repositório do usuário, site) e verificar a mesma checagem da 3.3
- [x] 3.5 Criar `docs/adrs/README.md` com o índice das 19 ADRs e verificar que todo arquivo `docs/adrs/0*.md` aparece no índice e todo link do índice existe
- [x] 3.6 Acrescentar à seção 22 da visão (`docs/product/vision.md`) a coluna com a ADR de cada decisão e verificar que D1–D27 apontam para uma ADR existente

## 4. Estrutura de pastas

- [x] 4.1 Criar `README.md` em `docs/standards/`, `docs/guides/` e `docs/runbooks/` explicando propósito e o que entra em cada pasta, e verificar que cada um aponta para a seção da visão correspondente
- [x] 4.2 Criar `eng/README.md` com a organização planejada de `eng/` (visão §17) e verificar que nenhuma subpasta vazia foi criada

## 5. Documentos de comunidade

- [x] 5.1 Escrever `README.md` (design §3) e verificar que não menciona comandos ou URLs que ainda não funcionam sem marcá-los como futuros
- [x] 5.2 Escrever `CONTRIBUTING.md` (fluxo OpenSpec, branches, pull requests, Conventional Commits em pt-BR, idioma e licença das contribuições) e verificar que os links para ADRs e para a visão resolvem
- [x] 5.3 Criar `CODE_OF_CONDUCT.md` com o Contributor Covenant 2.1 na tradução oficial em pt-BR e verificar que o canal de denúncia está preenchido ou marcado como pendente do endereço institucional
- [x] 5.4 Escrever `SECURITY.md` (relato privado pelo GitHub, versões suportadas) e `SUPPORT.md`, e verificar que nenhum dos dois manda relatar vulnerabilidade por issue pública
- [x] 5.5 Criar `CHANGELOG.md` no formato Keep a Changelog com a seção "Não lançado" registrando esta fundação, e verificar o formato

## 6. Instruções para agentes

- [x] 6.1 Escrever `AGENTS.md` (design §5) e verificar que cobre idioma, mapa de pastas, norma × specs, fluxo OpenSpec, decisões protegidas por ADR, segredos e commits
- [x] 6.2 Criar `CLAUDE.md` contendo apenas `@AGENTS.md` e verificar que o arquivo tem uma única linha de conteúdo
- [x] 6.3 Acrescentar `context` e `rules` ao `openspec/config.yaml` (design §9) e verificar com `openspec status --change repository-foundation --json` que o arquivo continua válido

## 7. GitHub

- [x] 7.1 Criar os formulários de issue, o `config.yml`, o modelo de pull request e o `CODEOWNERS` em `.github/` (design §8), e verificar que os YAML carregam sem erro com `python3 -c "import yaml,sys; [yaml.safe_load(open(f)) for f in sys.argv[1:]]" .github/ISSUE_TEMPLATE/*.yml`
- [x] 7.2 Escrever `docs/guides/maintainers/github-repository.md` com o roteiro de configuração manual (design §10) e verificar que nome, descrição e topics coincidem com a visão §17

## 8. Conferência final

- [x] 8.1 Verificar todos os links relativos em arquivos Markdown novos (script ad hoc ou `grep` + `test -e`) e corrigir os quebrados
- [x] 8.2 Verificar que nenhum arquivo novo contém segredo, chave privada ou dado pessoal além do nome do titular e verificar que `openspec validate repository-foundation` passa

## Workflow follow-up

- O mantenedor revisa as ADRs e os documentos antes do commit.
- Arquivar a mudança depois da revisão e do commit.
- Quando o remoto existir, seguir `docs/guides/maintainers/github-repository.md`.
