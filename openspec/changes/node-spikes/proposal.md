# Proposal

## Why

O `diagnose` vai responder, regra por regra, se um nó cumpre a norma, mas ainda não sabemos onde
a verdade de cada regra mora num Ubuntu Server 26.04 real: o que vem de fábrica, o que o
provedor muda e, principalmente, como o Docker convive com o UFW. A seção 20 da visão deixou
esses pontos para "a mudança que depender deles". Esta é essa mudança: ela vem antes do
`diagnose` porque uma premissa errada aqui (por exemplo, a cadeia `DOCKER-USER`, da qual dependem
as travas de firewall) mudaria o desenho dele.

## What Changes

- Novo subcomando interno `python3 -m hibex_sivn facts`: um coletor **só leitura**, só com a
  biblioteca padrão, que roda no nó e escreve um JSON **anonimizado** com os fatos de que o
  `diagnose` vai precisar (sistema, pacotes, usuários, SSH efetivo, firewall, Docker, sysctl,
  relógio, atualizações, rede, cloud-init). É o embrião da camada de coleta do `diagnose`.
- Pesquisa em duas máquinas: uma VM local com a imagem cloud oficial do Ubuntu 26.04 (base) e
  uma instância temporária da OVHcloud (provedor real), antes e depois de instalar o Docker do
  mesmo jeito que o Kamal instala.
- Experimento bloqueante, feito primeiro: o backend de firewall do Docker no 26.04, a existência
  da cadeia `DOCKER-USER` e se uma porta publicada por contêiner fura o UFW. Se uma premissa
  das ADRs 0011 ou 0022 cair, a mudança para e uma ADR nova é proposta antes de seguir.
- Nova pasta `docs/research/` com dois documentos: o resultado da pesquisa
  (`ubuntu-26.04-node.md`) e a tabela regra → evidência (`rule-evidence.md`), que diz, para cada
  regra de verificação automática, de onde o `diagnose` lê a verdade.
- Os JSONs coletados entram em `eng/tests/fixtures/facts/`, como registro e como fixtures para
  os testes do `diagnose`. Outros provedores podem contribuir com os seus.
- Não altera a norma: nenhum ID `SIVN-*` é criado, alterado ou retirado. Se a pesquisa mostrar
  que uma regra precisa mudar, isso vira uma mudança própria.

## Capabilities

### New Capabilities

- `node-facts`: o coletor de fatos do nó — invocação, garantia de só leitura, anonimização,
  formato do JSON e comportamento quando um fato não pode ser obtido.

### Modified Capabilities

Nenhuma.

## Impact

- Decisões da visão: D1 (malha e encaminhamento), D2 (Python só com a biblioteca padrão nos
  nós), D21 a D24 (endereçamento, papéis, portas de banco e usuários), e os pontos "Docker no
  Ubuntu 26.04", "Firewalls de provedor" e "Ubuntu 26.04 de fábrica" da seção 20.
- ADRs que a pesquisa testa: [ADR-0011](../../../docs/adrs/0011-firewall-and-exposure.md)
  (firewall e exposição), [ADR-0013](../../../docs/adrs/0013-users-and-access.md) (usuários),
  [ADR-0020](../../../docs/adrs/0020-node-baseline.md) (linha de base do nó) e
  [ADR-0022](../../../docs/adrs/0022-forwarding-with-docker.md) (encaminhamento com Docker).
  Segue as [ADR-0014](../../../docs/adrs/0014-python-and-toml.md) e
  [ADR-0025](../../../docs/adrs/0025-engineering-conventions.md).
- Arquivos novos: `eng/hibex_sivn/facts/`, testes em `eng/tests/`, `eng/tests/fixtures/facts/`,
  `docs/research/`.
- Arquivos alterados: `eng/hibex_sivn/cli.py` (subcomando), `AGENTS.md` (pasta nova na tabela),
  `docs/product/vision.md` (seção 20 remete à pesquisa), `CHANGELOG.md`, `eng/README.md`.
- Infraestrutura: uma VM local e uma instância temporária da OVHcloud, criadas e apagadas pelo
  mantenedor. Nenhum acesso do agente às máquinas.
- Sem dependências novas.
