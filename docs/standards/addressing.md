# Endereçamento (`ADDR`)

O papel de um endereço se lê no próprio IP: o terceiro octeto indica o papel do nó ou o tipo de
operador. A estrutura é a norma; a base das faixas é configurável
([ADR-0009](../adrs/0009-addressing.md)).

```
 NÓS: workload_cidr (padrão 10.50.0.0/16)   ESTAÇÕES: operator_cidr (padrão 172.16.0.0/16)
 -----------------------------------------   ----------------------------------------------
 10.50.0.x   reservado                       172.16.0.x   reservado
 10.50.1.x   web                             172.16.1.x   pessoas
 10.50.2.x   db                              172.16.2.x   automação (CI)
 10.50.3.x   backup                          172.16.3.x+  reservados
 10.50.4.x+  reservados (papéis futuros)
```

> **Escala pequena, por escolha.** Cada papel ocupa um único bloco `/24`: são até 254 nós por
> papel e até 254 estações por tipo, e a maior parte do espaço de endereços fica sem uso. Isso é
> proposital. O SIVN é feito para equipes e infraestruturas pequenas, de 3 a algumas dezenas de
> VPS, e troca escala por simplicidade: o papel se lê no próprio IP, e cada papel é um único bloco
> nas regras de firewall. Uma rede que precise de mais que isso já está numa escala em que a malha
> completa e a configuração nó a nó deixam de ser o melhor modelo, e outros modelos servem melhor.

## Regras

### SIVN-ADDR-001

Todo nó **DEVE** ter um endereço na faixa de workloads, uma rede `/16` declarada em
`workload_cidr` (padrão `10.50.0.0/16`).

- **Tipo:** contrato · **Aplica-se a:** arquivo de definição · **Verificação:** automática
- **Origem:** [ADR-0009](../adrs/0009-addressing.md) · **Desde:** 0.1.0

### SIVN-ADDR-002

O terceiro octeto do endereço de um nó **DEVE** corresponder ao papel dele: `1` para `web`, `2`
para `db` e `3` para `backup`. O último octeto **DEVE** estar entre 1 e 254.

- **Tipo:** contrato · **Aplica-se a:** arquivo de definição · **Verificação:** automática
- **Origem:** [ADR-0009](../adrs/0009-addressing.md) · **Desde:** 0.1.0

> Nota: `10.50.2.7` é, sem consultar nada, um nó db. O terceiro octeto `0` e os de `4` em diante
> são reservados. O limite de 254 nós por papel é deliberado (veja a abertura desta área).

### SIVN-ADDR-003

Toda estação **DEVE** ter um endereço na faixa de operadores, uma rede `/16` declarada em
`operator_cidr` (padrão `172.16.0.0/16`), com o terceiro octeto `1` para pessoas e `2` para
automação. O último octeto **DEVE** estar entre 1 e 254.

- **Tipo:** contrato · **Aplica-se a:** arquivo de definição · **Verificação:** automática
- **Origem:** [ADR-0009](../adrs/0009-addressing.md) · **Desde:** 0.1.0

> Nota: os demais valores do terceiro octeto são reservados.

### SIVN-ADDR-004

Cada endereço **DEVE** ser único na rede.

- **Tipo:** contrato · **Aplica-se a:** arquivo de definição · **Verificação:** automática
- **Origem:** [ADR-0009](../adrs/0009-addressing.md) · **Desde:** 0.1.0

### SIVN-ADDR-005

As faixas de workloads e de operadores **NÃO DEVEM** se sobrepor. Elas **NÃO DEVERIAM** se
sobrepor às redes usadas pelo Docker nos nós nem às redes do provedor.

- **Tipo:** contrato · **Aplica-se a:** arquivo de definição · **Verificação:** automática
- **Origem:** [ADR-0009](../adrs/0009-addressing.md) · **Desde:** 0.1.0

> Nota: por padrão, o Docker usa as faixas de `172.17.0.0/16` a `172.31.0.0/16` e de
> `192.168.0.0/16`; por isso a faixa de operadores padrão é `172.16.0.0/16`.
