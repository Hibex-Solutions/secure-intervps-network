# ADR-0010 — Um papel por nó e mínimo de 3 VPS

- **Situação:** aceita
- **Data:** 2026-12-06
- **Decisões da visão:** D22 (seção 8.1 de [`docs/product/vision.md`](../product/vision.md))

## Contexto

Os nós têm papéis: **web** (aplicações e única porta para o público), **db** (bancos e backups
locais) e **backup** (centralização, retenção e cópia externa). Equipes pequenas são tentadas a
juntar papéis para economizar uma VPS, mas o isolamento entre a aplicação exposta, os dados e
os backups é o principal argumento de segurança do padrão.

## Decisão

1. Na versão 1, cada nó **DEVE** ter **exatamente um papel**: `web`, `db` ou `backup`.
2. Uma rede SIVN **DEVE** ter **no mínimo um nó de cada papel**, ou seja, no mínimo 3 VPS.
3. **PODE** haver vários nós do mesmo papel.
4. No arquivo de definição, o papel é um campo simples (`role = "db"`).

## Alternativas consideradas

- **Vários papéis por nó** (`roles = ["web", "db"]`): permitiria 1 ou 2 VPS, mas um nó web
  comprometido daria acesso direto aos dados; desfaz o isolamento.
- **Papéis opcionais (rede só com web e db)**: sem nó backup, os backups ficam na mesma
  máquina dos bancos.

## Consequências

- O custo mínimo é de 3 VPS. A documentação deve deixar isso claro desde a página do produto.
- Regras de firewall e verificações ficam simples: cada nó tem um conjunto único de regras.
- Combinar papéis numa versão futura será uma mudança da norma, com versão nova.

## Referências

- [ADR-0009](0009-addressing.md) — endereçamento por papel
- [ADR-0017](0017-backup.md) — backup
