# ADR-0012 — Docker e Kamal para execução e deploy

- **Situação:** aceita
- **Data:** 2026-12-06
- **Decisões da visão:** seção 7 de [`docs/product/vision.md`](../product/vision.md)

## Contexto

Equipes pequenas precisam implantar e atualizar sistemas em poucas VPS sem operar um
orquestrador. O padrão precisa de uma forma única de executar aplicações e bancos, para que
firewall, usuários e backups possam ser definidos de antemão.

## Decisão

1. Aplicações e bancos rodam em **contêineres Docker** nos nós web e db.
2. O deploy é feito com o **Kamal**, a partir de uma estação de operador ou de um runner de CI
   cadastrado como operador de automação (`172.16.2.x`), **sempre pela VPN** e com o
   `deploy-user` ([ADR-0013](0013-users-and-access.md)).
3. Nos nós web, o proxy do Kamal atende 80/443 e cuida do TLS.
4. Bancos podem ser acessórios do Kamal nos nós db, publicados somente no endereço da VPN.
5. O SIVN prepara os nós para o Kamal; ele não substitui nem encapsula a configuração do Kamal
   de cada sistema, que continua no repositório de cada aplicação.

## Alternativas consideradas

- **Kubernetes (k3s) ou Nomad**: poderosos, mas exigem operar um plano de controle; fora do
  público do padrão.
- **Docker Swarm**: simples, mas com futuro incerto e sem o fluxo de deploy do Kamal.
- **Docker Compose com scripts próprios**: cada equipe reinventaria deploy sem interrupção,
  TLS e rollback.

## Consequências

- O grupo `docker` equivale a root; isso é declarado na norma
  ([ADR-0013](0013-users-and-access.md)).
- Portas publicadas pelo Docker exigem as travas da `DOCKER-USER`
  ([ADR-0011](0011-firewall-and-exposure.md)).
- A estação do operador precisa do Kamal e do Docker
  ([ADR-0016](0016-operator-workstations.md)).
- Os guias mostram trechos de `config/deploy.yml` com os endereços da VPN.

## Referências

- <https://kamal-deploy.org>
