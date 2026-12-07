# Proposal

## Why

A norma é o produto do SIVN ([visão, seção 5](../../../../docs/product/vision.md#5-o-que-o-sivn-é-três-camadas)),
mas `docs/standards/` ainda está vazia. As regras existem hoje só como texto corrido na visão
(seção 8) e nas ADRs. Sem regras com ID, o ferramental não tem o que verificar nem citar, e quem
quer adotar o padrão não tem como dizer se uma rede está conforme. A norma v0 é o segundo passo
da [seção 21 da visão](../../../../docs/product/vision.md#21-próximos-passos), e o ferramental
depende dela.

## What Changes

- **Norma v0 em `docs/standards/`**, com oito áreas, uma por arquivo, e regras com ID
  `SIVN-<ÁREA>-<NNN>`:
  - `STACK`: a pilha imposta (Ubuntu Server 26.04, WireGuard, UFW, Docker, Kamal);
  - `BASE`: a linha de base do nó (SSH, atualizações, relógio, fuso, hostname);
  - `ROLE`: papéis e tamanho mínimo da rede;
  - `ADDR`: endereçamento;
  - `WG`: malha WireGuard e chaves;
  - `USR`: usuários e acesso;
  - `FW`: exposição e firewall;
  - `BKP`: backup, retenção e restauração.
- **Formato das regras**: cada regra é de *contrato* (nomes, caminhos e escolhas que outras
  peças precisam encontrar literalmente) ou de *resultado* (propriedade observável, sem
  prescrever o mecanismo). Cada uma traz os metadados tipo, a que se aplica, forma de
  verificação, origem e versão de entrada.
- **Conformidade**: definição do que é uma rede conforme a uma versão da norma (todas as regras
  **DEVE** e **NÃO DEVE** aplicáveis; **DEVERIA** só gera aviso).
- **Glossário** da norma, com os termos normativos da RFC 2119 em pt-BR.
- **ADR-0020, linha de base do nó**: decisão nova, que não estava na visão: SSH só por chave,
  sem root e só para as contas da norma; atualizações de segurança automáticas, sem reinício
  automático; relógio sincronizado; fuso UTC recomendado; hostname igual ao nome do nó.
- **ADR-0021, formato da norma**: regras de contrato × resultado, metadados de cada regra,
  definição de conformidade e estabilidade dos IDs antes da 1.0.
- **Atualizações de apoio**: índice de ADRs, `docs/standards/README.md`, `AGENTS.md` (estado
  do projeto e áreas da norma) e `CHANGELOG.md`.

A mudança **cria a norma**. Todos os IDs `SIVN-*` desta mudança são novos e entram na versão
0.1.0. Nenhum ID é alterado ou retirado, porque não existe nenhum ainda.

## Capabilities

### New Capabilities

Nenhuma. A norma é documentação normativa para quem adota o padrão; ela não descreve
comportamento do ferramental, do instalador ou do site. As especificações que citam os IDs
(por exemplo, o que o `diagnose` verifica) nascem na mudança do ferramental. Por isso a mudança
declara `skip_specs: true`.

### Modified Capabilities

Nenhuma.

## Impact

- **Decisões da visão transformadas em regras:**
  - D1 (malha completa, [ADR-0008](../../../../docs/adrs/0008-wireguard-full-mesh.md));
  - D6, D16 e D26 (backup, [ADR-0017](../../../../docs/adrs/0017-backup.md));
  - D10 (versão única, [ADR-0006](../../../../docs/adrs/0006-versioning-and-distribution.md));
  - D12 (norma × especificações, [ADR-0004](../../../../docs/adrs/0004-standard-and-specs.md));
  - D21 (endereçamento, [ADR-0009](../../../../docs/adrs/0009-addressing.md));
  - D22 (papéis, [ADR-0010](../../../../docs/adrs/0010-one-role-per-node.md));
  - D23 (portas de banco por serviço, [ADR-0011](../../../../docs/adrs/0011-firewall-and-exposure.md));
  - D24 (usuários, [ADR-0013](../../../../docs/adrs/0013-users-and-access.md)).

  A pilha imposta vem das ADRs [0007](../../../../docs/adrs/0007-ubuntu-server-26-04.md) e
  [0012](../../../../docs/adrs/0012-docker-and-kamal.md).
- **ADRs novas:** 0020 (linha de base do nó) e 0021 (formato da norma). Nenhuma ADR existente é
  alterada ou substituída; a 0021 complementa a [ADR-0004](../../../../docs/adrs/0004-standard-and-specs.md).
- **Arquivos novos:** `docs/standards/glossary.md`, oito arquivos de área,
  `docs/adrs/0020-node-baseline.md` e `docs/adrs/0021-standard-format.md`.
- **Arquivos alterados:** `docs/standards/README.md`, `docs/adrs/README.md`, `AGENTS.md` e
  `CHANGELOG.md`.
- **Sem código** e sem dependências novas.
- **Mudanças seguintes:** o ferramental passa a citar os IDs criados aqui. Os spikes da seção 20
  da visão não bloqueiam esta mudança, porque as regras de segurança descrevem o resultado
  esperado, não o mecanismo.
