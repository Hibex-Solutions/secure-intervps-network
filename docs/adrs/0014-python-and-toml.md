# ADR-0014 — Ferramental em Python 3 e definição única em TOML

- **Situação:** aceita
- **Data:** 2026-12-06
- **Decisões da visão:** D2 e D3 (seções 9 e 10 de [`docs/product/vision.md`](../product/vision.md))

## Contexto

O ferramental lê a descrição da rede, diagnostica cada nó e aplica a configuração. Ele roda em
VPS recém-entregues, onde o padrão proíbe pré-setup manual, e nas estações dos operadores.
Shell puro é ruim para ler formatos estruturados e para gerar relatórios; o formato do arquivo
precisa ser legível, aceitar comentários e ser lido sem instalar nada.

## Decisão

1. O ferramental é escrito em **Python 3** e, no que roda nos nós, usa **somente a biblioteca
   padrão**.
2. A rede inteira é descrita num **único arquivo TOML**, o **`sivn-network.toml`**: rede, nós,
   serviços e operadores. A mesma cópia vai para todos os nós; cada nó se identifica pelo
   hostname ou por uma opção do CLI.
3. Os nós e operadores são **tabelas com chave** (`[nodes.db-01]`, `[operators.<nome>]`), para
   que o próprio TOML recuse nomes duplicados.
4. Um **JSON Schema** (`eng/schemas/`) descreve o arquivo e é usado para validação e para
   documentação.
5. O código segue as convenções da comunidade Python (PEP 8, formatação automática definida na
   mudança do ferramental) e o arquivo TOML segue um estilo único, alinhado e comentado, gerado
   pelo assistente.
6. Nas estações, a versão mínima é **Python 3.11**, a primeira com `tomllib`.

## Alternativas consideradas

- **YAML**: coerente com o `deploy.yml` do Kamal, mas não tem leitor na biblioteca padrão do
  Python e tem armadilhas conhecidas (tipos implícitos, indentação).
- **JSON**: lido pela biblioteca padrão, mas sem comentários e pouco legível para editar à mão.
- **Perl**: presente no Ubuntu, mas sem leitores de YAML ou TOML no núcleo e com menos pessoas
  familiarizadas hoje.
- **Shell puro**: frágil para formatos estruturados e para relatórios.
- **Um arquivo geral mais um por nó**: duas fontes que podem divergir; cada nó precisa conhecer
  todos os peers de qualquer forma.

## Consequências

- O `tomllib` só lê TOML; o assistente que escreve o arquivo gera o texto ele mesmo, sem
  dependência.
- Validar com JSON Schema sem dependências nos nós exige um validador próprio e pequeno, ou
  restringir a validação completa à estação. A mudança do ferramental decide.
- **Ponto a validar:** a versão do Python na imagem do Ubuntu 26.04 de cada provedor
  ([ADR-0007](0007-ubuntu-server-26-04.md)).

## Referências

- <https://toml.io/pt/v1.0.0>
- <https://docs.python.org/3/library/tomllib.html>
