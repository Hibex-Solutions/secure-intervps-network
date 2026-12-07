# ADR-0024 — Validação do arquivo de definição: esquema como fonte e validador próprio

- **Situação:** aceita
- **Data:** 2026-12-07
- **Decisões da visão:** D2 e D3 (seção 9 de [`docs/product/vision.md`](../product/vision.md))

## Contexto

A [ADR-0014](0014-python-and-toml.md) decidiu que a rede é descrita num único
`sivn-network.toml`, que um JSON Schema em `eng/schemas/` o descreve e que o ferramental usa só a
biblioteca padrão nos nós. Ela deixou em aberto como validar o arquivo contra o esquema sem
dependências.

Validar o arquivo envolve dois tipos de checagem:

- **estrutura**: campos obrigatórios, tipos, valores aceitos, campos desconhecidos;
- **regras da norma**: papéis completos, octeto do papel, endereços únicos, retenção do nó
  backup. Essas regras comparam partes do arquivo entre si, o que o JSON Schema expressa mal.

O arquivo é validado na estação, antes do commit, e no nó, antes de qualquer `diagnose` ou
`apply`.

## Decisão

1. **Duas camadas.** A estrutura é validada pelo JSON Schema; as regras da norma são funções em
   Python, uma por ID, que só rodam se a estrutura estiver correta.
2. **O esquema é a única fonte da estrutura.** Os valores padrão (porta, protocolo, retenção)
   também ficam no esquema, em `default`.
3. **Um validador próprio**, só com a biblioteca padrão, implementa o subconjunto do JSON Schema
   (draft 2020-12) que o esquema usa. Um teste percorre o esquema e falha se ele usar uma
   palavra-chave que o validador não implemente.
4. **O mesmo código** valida o arquivo na estação e no nó.
5. **O esquema é publicado pelo site**, com um `$id` estável por versão, para que editores com
   suporte a JSON Schema em TOML (como a extensão Even Better TOML) autocompletem e sublinhem
   erros no `sivn-network.toml`.

## Alternativas consideradas

- **Validação só em Python, com o esquema como documentação**: não exige um validador genérico,
  mas cria duas fontes que divergem com o tempo.
- **Biblioteca `jsonschema`**: completa e pronta, mas é uma dependência externa, e o nó também
  precisa validar o arquivo.
- **Validar só na estação**: o nó receberia um arquivo sem garantia, e o `apply` teria de
  confiar nele.

## Consequências

- Usar no esquema uma palavra-chave nova do JSON Schema exige implementá-la e testá-la no
  validador.
- O `diagnose` e o `apply` reutilizam o carregamento e as regras do arquivo.
- A mudança do site publica o esquema de cada versão em `/vX.Y/schemas/`.

## Referências

- [ADR-0014](0014-python-and-toml.md): Python e TOML
- [ADR-0021](0021-standard-format.md): formato da norma e IDs
- JSON Schema 2020-12: <https://json-schema.org/draft/2020-12>
