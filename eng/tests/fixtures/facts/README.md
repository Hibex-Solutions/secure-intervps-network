# Fatos coletados de nós reais

JSONs gerados pelo `python3 -m hibex_sivn facts` em máquinas de pesquisa, já anonimizados. Servem
de registro da [pesquisa sobre o nó](../../../../docs/research/ubuntu-26.04-node.md) e de fixtures
para os testes do `diagnose`.

- **Nome:** `<rótulo>-<etapa>.json`, com o rótulo do ambiente (por exemplo, `vm-local` ou
  `ovhcloud-public-cloud`) e a etapa (`fresh`, `docker` ou `experiment`).
- **Antes de acrescentar um arquivo**, revise-o: o teste `test_facts_fixtures` recusa qualquer JSON
  desta pasta com IP público fora das faixas de documentação, MAC fora da faixa de documentação ou
  algo com formato de chave, mas nenhuma verificação automática substitui a revisão.
