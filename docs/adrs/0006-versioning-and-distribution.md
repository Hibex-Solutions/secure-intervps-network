# ADR-0006 — Versão semver única e distribuição por releases imutáveis

- **Situação:** aceita
- **Data:** 2026-12-06
- **Decisões da visão:** D8 e D10 (seção 15 de [`docs/product/vision.md`](../product/vision.md))

## Contexto

Quem adota o SIVN 1.0 precisa continuar tendo, depois do lançamento da 2.0, a documentação, os
scripts e o instalador da 1.0 funcionando. A norma, o ferramental e o formato do
`sivn-network.toml` evoluem juntos: um `diagnose` só faz sentido contra a versão da norma que
ele implementa.

## Decisão

1. **Uma única versão semver** para norma, ferramental e formato do arquivo de definição. A
   versão **major** muda quando a norma ou o formato do arquivo deixam de ser compatíveis; a
   **minor** acrescenta regras ou recursos compatíveis; a **patch** corrige.
2. **A `main` é a próxima versão**, instável. Cada lançamento é uma tag `vX.Y.Z` e uma release
   no GitHub com o pacote do ferramental, os templates e os arquivos `.sha256`.
3. **Releases são imutáveis.** O que foi publicado numa tag não é substituído; uma correção é
   uma nova versão patch.
4. **Documentação por versão X.Y; scripts por tag exata.** A documentação de `/v1.0/` mostra a
   1.0.x mais recente. O instalador de uma linha X.Y baixa a X.Y.z mais recente e grava a versão
   exata no `sivn.lock` do repositório de infraestrutura do usuário.
5. **Instalação por uma linha**, apenas em `sh`:
   `curl -fsSL https://vpsnetwork.hibex.co/install.sh | sh` (versão mais recente) ou
   `curl -fsSL https://vpsnetwork.hibex.co/vX.Y/install.sh | sh` (linha fixa). O instalador
   confere o `.sha256` de tudo o que baixa. Não há instalador em PowerShell
   ([ADR-0016](0016-operator-workstations.md)).

## Alternativas consideradas

- **Versões separadas para norma e ferramental**: exigiria uma matriz de compatibilidade que
  ninguém consultaria.
- **Só a versão mais recente disponível**: quebraria quem não pode atualizar agora.
- **Instalar pelo PyPI (`pip install`)**: depende do pip e de ambientes Python na estação; o
  pacote da release com checksum é mais simples e não exige rede além do GitHub.

## Consequências

- Toda release precisa de notas no `CHANGELOG.md` e, quando major, de um runbook de migração.
- O site mantém uma pasta por versão X.Y ([ADR-0019](0019-site.md)).
- O formato `curl | sh` exige que o script seja curto, legível e verificável antes de rodar; a
  documentação mostra também como baixar, ler e só depois executar.

## Referências

- <https://semver.org/lang/pt-BR/>
- [ADR-0004](0004-standard-and-specs.md)
