# Tasks

As tarefas marcadas com **(mantenedor)** são executadas pelo mantenedor nas máquinas dele; o
agente prepara os roteiros e analisa o que for entregue.

## 1. Coletor `facts`

- [x] 1.1 Implementar o executor com a lista fixa de comandos de consulta (design §2): `subprocess.run` sem shell, tempo-limite de 10 s, motivos de indisponibilidade (comando não encontrado, permissão, tempo esgotado, erro) e leitura de arquivos só para leitura, com testes que cubram a recusa de comando fora da lista e cada motivo
- [x] 1.2 Implementar o anonimizador em duas passadas (design §3) com testes de cada substituição (IPv4 e IPv6 públicos com substituto consistente, MAC, hostname, contas de pessoas, formato de chave) e de que endereços privados e as contas previstas pela norma ficam
- [x] 1.3 Implementar o catálogo de fatos por área (design §2), o formato do JSON e o subcomando `facts` (`--output`, `--label`, aviso sem root, códigos de saída), com testes de ponta a ponta de cada cenário da spec `node-facts` usando comandos simulados
- [x] 1.4 Criar `eng/tests/fixtures/facts/` e o teste que varre os JSONs dela à procura de IP público fora das faixas de documentação, MAC fora da faixa de documentação e formato de chave, e verificar que o teste falha com um JSON plantado com esses dados

## 2. Roteiro dos experimentos

- [x] 2.1 Conferir no código do Kamal como ele instala o Docker nos servidores e escrever `docs/research/README.md` e a seção "Como reproduzir" de `docs/research/ubuntu-26.04-node.md` (design §4): VM local, instalação do Docker, experimento 1 com o SSH permitido antes de ativar o UFW, teste de fora para dentro na OVHcloud e coleta em cada etapa

## 3. Coleta e portão

- [ ] 3.1 **(mantenedor)** Na VM local: coletar `vm-local-fresh`, instalar o Docker, coletar `vm-local-docker`, rodar o experimento 1, coletar `vm-local-experiment`, revisar os três JSONs e entregá-los com as observações do experimento
- [ ] 3.2 Analisar o experimento 1 e aplicar o portão (design §5): se a cadeia `DOCKER-USER` não existir no caminho padrão ou não fechar a porta publicada, parar e propor uma ADR antes de seguir
- [ ] 3.3 **(mantenedor)** Na OVHcloud: criar a instância com Ubuntu 26.04, testar as portas de fora antes do UFW, repetir as etapas da VM (`ovhcloud-...-fresh`, `-docker`, `-experiment`), entregar os JSONs revisados e as observações e apagar a instância

## 4. Resultados

- [ ] 4.1 Acrescentar os JSONs a `eng/tests/fixtures/facts/` e verificar que o teste de varredura passa
- [ ] 4.2 Escrever os resultados em `docs/research/ubuntu-26.04-node.md`: o que vem de fábrica, o Docker com o firewall, as diferenças entre a VM e a OVHcloud, os pontos da seção 20 da visão respondidos e como contribuir com outro provedor
- [ ] 4.3 Escrever `docs/research/rule-evidence.md` com uma linha para cada regra de verificação automática que depende do nó, e verificar que todas as regras automáticas fora das verificadas pelo `validate` aparecem nela

## 5. Documentação

- [ ] 5.1 Acrescentar `docs/research/` à tabela do `AGENTS.md`, remeter a seção 20 da visão à pesquisa, documentar o `facts` no `eng/README.md` e registrar a mudança no `CHANGELOG.md`

## 6. Verificação final

- [ ] 6.1 Rodar lint, formatação e testes completos, `openspec validate node-spikes --strict` e a conferência de links do repositório (0 quebrados)

## Workflow follow-up

- Se o portão do experimento 1 levar a uma ADR, o mantenedor a revisa e aceita antes do merge.
- Commit em branch própria e pull request.
- Arquivar a mudança depois do merge, sincronizando a spec `node-facts` para `openspec/specs/` e acrescentando um `../` aos links relativos dos artefatos arquivados.
