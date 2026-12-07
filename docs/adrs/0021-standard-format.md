# ADR-0021 — Formato da norma: contrato e resultado, conformidade e versão

- **Situação:** aceita
- **Data:** 2026-12-07
- **Decisões da visão:** D12 (seção 18 de [`docs/product/vision.md`](../product/vision.md)), D10

## Contexto

A [ADR-0004](0004-standard-and-specs.md) decidiu onde a norma fica, o formato dos IDs
(`SIVN-<ÁREA>-<NNN>`) e os termos da RFC 2119. Ela não decidiu **como uma regra é escrita**, o
que acompanha cada regra nem quando uma rede pode se dizer conforme.

Três forças pesam aqui:

- Parte das regras descreve propriedades de segurança cujo mecanismo ainda depende de
  validação. O backend de firewall do Docker no Ubuntu 26.04, do qual dependem as travas da
  [ADR-0011](0011-firewall-and-exposure.md), é um spike pendente (visão, seção 20).
- A norma quer poder ser adotada por quem não usa o `hibex-sivn`.
- Outra parte das regras são nomes e caminhos que outras peças precisam encontrar exatamente
  assim: a interface `sivn0`, a conta `deploy-user`, a pasta `/backups/{app}/...`.

## Decisão

1. **Cada regra tem um de dois tipos:**
   - **contrato**: nomes, caminhos, faixas e escolhas que outras peças precisam encontrar
     literalmente. A pilha imposta (Ubuntu, WireGuard, UFW, Docker, Kamal, restic) é contrato;
   - **resultado**: uma propriedade observável, escrita **sem prescrever o mecanismo**. Por
     exemplo, "uma porta publicada por contêiner num nó web NÃO DEVE ser alcançável da internet,
     exceto 80/443", e não "DEVE haver regras na cadeia `DOCKER-USER`".
2. **O mecanismo das ADRs continua valendo como decisão de implementação** do ferramental e vai
   para as especificações e os guias. Uma regra de resultado não contraria a ADR que escolheu o
   mecanismo.
3. **Anatomia de uma regra:**
   - o título da seção é **só o ID** (`### SIVN-FW-005`), para que a âncora seja `#sivn-fw-005`
     no GitHub e no site;
   - em seguida vem uma frase normativa, com o termo da RFC 2119 em negrito;
   - depois, os metadados **Tipo** (contrato ou resultado), **Aplica-se a**, **Verificação**,
     **Origem** e **Desde**;
   - por fim, notas opcionais e **não normativas**, em bloco de citação começando por "Nota:".
4. **Aplica-se a** é um destes valores, ou uma combinação deles: `web`, `db`, `backup`,
   `todos os nós`, `estação`, `arquivo de definição` ou `rede` (propriedade do conjunto).
5. **Verificação** é `automática`, quando o ferramental consegue verificar numa máquina ou no
   arquivo, ou `manual`, quando exige uma pessoa.
6. **Conformidade:** uma rede é **conforme à versão X.Y** da norma quando o arquivo de definição,
   todos os nós e todas as estações declaradas cumprem todas as regras **DEVE** e **NÃO DEVE**
   que se aplicam a eles. **DEVERIA** e **NÃO DEVERIA** não cumpridas não quebram a
   conformidade; o `diagnose` mostra um aviso.
7. **Versão:** a primeira versão publicada da norma é a 0.1.0. Antes da 1.0, uma regra **PODE**
   mudar de texto ou de força numa versão minor. A partir da 1.0, enfraquecer ou retirar uma
   regra exige versão major. IDs nunca são reaproveitados.
8. **Numeração:** os IDs começam em `001` em cada área, na ordem do arquivo. Uma regra retirada
   mantém o título, ganha a linha **Retirada em:** X.Y.Z e tem o texto riscado.
9. **Cada regra fica numa única área**, mesmo quando o tema atravessa várias. As áreas remetem
   umas às outras pelo ID.

## Alternativas consideradas

- **Regras de mecanismo** ("DEVE haver regras na `DOCKER-USER`"): são mais concretas, mas
  prendem a norma a `iptables` ou `nftables`, fazem do spike do Docker um bloqueio da norma e
  excluem quem adota o padrão sem o `hibex-sivn`.
- **Metadados numa tabela única por arquivo**: é mais compacto, mas separa a regra do contexto
  dela e dificulta linkar uma regra isolada.
- **Registro formal de exceções no arquivo de definição** (para DEVERIA não cumpridas): fica
  para quando houver demanda. Na 0.x, o aviso do `diagnose` basta.

## Consequências

- As especificações do ferramental dizem **como** verificar cada regra de resultado. Uma regra
  que se mostrar inverificável numa máquina passa a ter verificação **manual** numa versão 0.x.
- A estabilidade antes da 1.0 vale só para os IDs. Quem adota uma versão 0.x sabe que o texto e
  a força ainda podem mudar.
- O gerador do site ([ADR-0019](0019-site.md)) precisa preservar as âncoras dos títulos de
  regra.

## Referências

- [ADR-0004](0004-standard-and-specs.md), complementada por esta ADR
- [ADR-0006](0006-versioning-and-distribution.md): versão semver única
- [`docs/standards/README.md`](../standards/README.md)
- RFC 2119: <https://www.rfc-editor.org/rfc/rfc2119>
