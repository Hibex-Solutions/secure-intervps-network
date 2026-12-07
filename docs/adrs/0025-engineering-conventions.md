# ADR-0025 — Convenções de engenharia do código Python

- **Situação:** aceita
- **Data:** 2026-12-07
- **Decisões da visão:** D2 (seção 10 de [`docs/product/vision.md`](../product/vision.md))

## Contexto

A [ADR-0014](0014-python-and-toml.md) decidiu que o ferramental é escrito em Python 3, que segue
as convenções da comunidade e que a ferramenta de formatação seria definida na mudança do
ferramental. O primeiro código do repositório precisa de convenções que valham para todas as
mudanças seguintes: como testar, como formatar, quais versões do Python suportar e o que a CI
confere.

O ferramental não tem dependências em tempo de execução. Quem contribui deveria conseguir rodar
os testes sem instalar nada além do Python.

## Decisão

1. **Testes com `unittest`**, da biblioteca padrão, em `eng/tests/`, rodados com
   `python3 -m unittest discover -s eng/tests`.
2. **Formatação e lint com o ruff** (`ruff format` e `ruff check`), com a versão e a
   configuração fixadas no `pyproject.toml`. O ruff é a única ferramenta de desenvolvimento
   necessária.
3. **Versões do Python:** o código roda a partir do 3.11, o mínimo das estações. A CI testa
   todas as versões suportadas, do 3.11 até a versão do Ubuntu dos nós.
4. **Anotações de tipo** em todo o código. Um verificador de tipos na CI fica para quando o
   código crescer.
5. **Idioma:** identificadores em inglês, mensagens ao usuário em pt-BR
   ([ADR-0002](0002-language.md)). Chaves e valores de saídas para automação (JSON) são em
   inglês, porque são contrato.
6. **CI no GitHub Actions**, em todo push e pull request: lint e testes em cada versão
   suportada. Os checks passam a ser obrigatórios na `main`.

## Alternativas consideradas

- **pytest**: melhor ergonomia e saída, mas exige instalar um pacote para rodar os testes.
- **black, flake8 e isort**: três ferramentas para o que o ruff faz sozinho.
- **Testar só a versão mais recente do Python**: esconderia incompatibilidades com o 3.11 das
  estações.
- **mypy na CI desde já**: custo de configuração e de manutenção maior que o benefício enquanto
  o código é pequeno.

## Consequências

- Os testes rodam em qualquer máquina com Python 3.11 ou mais recente, sem instalar nada.
- Recursos do Python posteriores ao 3.11 só podem ser usados quando o mínimo das estações subir.
- Atualizar o ruff é uma mudança explícita do `pyproject.toml`.

## Referências

- [ADR-0014](0014-python-and-toml.md): Python e TOML
- [ADR-0024](0024-definition-file-validation.md): validação do arquivo de definição
- Ruff: <https://docs.astral.sh/ruff/>
