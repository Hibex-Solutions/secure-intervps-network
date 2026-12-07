# ADR-0009 — Endereçamento: papel no terceiro octeto

- **Situação:** aceita
- **Data:** 2026-12-06
- **Decisões da visão:** D21 (seção 8.3 de [`docs/product/vision.md`](../product/vision.md))

## Contexto

A rede overlay precisa de um plano de endereços que separe máquinas (workloads) de pessoas
(operadores), cresça sem renumerar e permita regras de firewall e verificações simples. As
faixas também não podem colidir com as redes que o Docker cria por padrão (de `172.17.0.0/16`
a `172.31.0.0/16` e `192.168.0.0/16`) nem, de preferência, com as redes privadas comuns de
provedores.

## Decisão

1. **Workloads** em `10.50.0.0/16`, com o **papel no terceiro octeto**:
   `10.50.0.x` reservado, `10.50.1.x` web, `10.50.2.x` db, `10.50.3.x` backup; `10.50.4.x` em
   diante reservados para papéis futuros.
2. **Operadores** em `172.16.0.0/16`: `172.16.0.x` reservado, `172.16.1.x` pessoas,
   `172.16.2.x` automação (CI).
3. **A estrutura é a norma; a base é configurável.** `10.50` e `172.16` são os valores padrão
   de `workload_cidr` e `operator_cidr` no `sivn-network.toml` e podem ser trocados se colidirem
   com a rede do provedor ou com outra VPN da equipe. O terceiro octeto continua indicando o
   papel.
4. O `diagnose` **DEVE** verificar que o endereço de cada nó está na faixa do seu papel.

## Alternativas consideradas

- **Uma única `/24` com faixas por papel** (como no rascunho anterior: web `.11`–`.19`, db
  `.21`–`.29`): o papel só se lê consultando a tabela, e cada papel fica com poucos endereços.
- **Faixas livres, definidas pelo usuário**: flexível, mas sem nada a verificar e sem leitura
  imediata do papel.
- **IPv6 na overlay**: fica fora da v1 (visão, seção 19).

## Consequências

- `10.50.2.7` é um nó db e `172.16.1.4` é uma pessoa, sem consultar nada.
- Até 254 nós por papel e espaço para novos papéis.
- Um `/16` tem um pouco mais de chance de colidir com redes privadas de provedores; a base
  configurável resolve.

## Referências

- [ADR-0008](0008-wireguard-full-mesh.md) — malha WireGuard
- [ADR-0010](0010-one-role-per-node.md) — papéis
