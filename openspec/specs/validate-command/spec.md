# validate-command Specification

## Purpose

Define o comando que valida um arquivo de definição na estação ou no nó: como ele é chamado, o
relatório que mostra, a saída em JSON para automação e os códigos de saída.

## Requirements

### Requirement: Invocação
O sistema DEVE (SHALL) oferecer o comando `validate`, executável como
`python3 -m hibex_sivn validate [arquivo]`, que valida o arquivo indicado ou, sem argumento, o
`sivn-network.toml` do diretório atual, usando só a biblioteca padrão do Python 3.11 ou mais
recente.

#### Scenario: Arquivo padrão
- **WHEN** a pessoa roda `python3 -m hibex_sivn validate` num diretório com `sivn-network.toml`
- **THEN** o sistema valida esse arquivo

#### Scenario: Arquivo inexistente
- **WHEN** o arquivo indicado não existe
- **THEN** o sistema informa que o arquivo não foi encontrado e sai com o código 2

### Requirement: Somente leitura
O comando `validate` NÃO DEVE (SHALL NOT) alterar o arquivo de definição nem qualquer outro
arquivo ou configuração da máquina.

#### Scenario: Arquivo intacto
- **WHEN** o comando termina, com ou sem falhas
- **THEN** o conteúdo e a data de modificação do arquivo de definição não mudam

### Requirement: Relatório para pessoas
O sistema DEVE (SHALL) mostrar, em português do Brasil, os erros de estrutura, quando houver, ou
um resultado por regra verificada, com o nível (`FALHA`, `AVISO` ou `OK`), o ID da regra, o nó
ou o operador envolvido e uma mensagem, e terminar com um resumo: `CONFORME` ou `NÃO CONFORME`,
com a contagem de falhas e de avisos.

#### Scenario: Falha de regra
- **WHEN** o nó `db-01` viola SIVN-ADDR-002
- **THEN** o relatório mostra uma linha `FALHA` com `SIVN-ADDR-002`, o nome `db-01` e a faixa esperada

#### Scenario: Resumo conforme com avisos
- **WHEN** o arquivo não tem falhas e tem um aviso
- **THEN** o resumo diz `CONFORME` e informa 0 falhas e 1 aviso

#### Scenario: Regras cumpridas
- **WHEN** o arquivo cumpre as regras verificadas
- **THEN** o relatório informa quantas regras foram cumpridas, sem uma linha por regra

### Requirement: Link para a regra
Cada falha ou aviso ligado a uma regra DEVE (SHALL) trazer o link da regra na documentação da
versão da norma declarada no arquivo, no formato
`https://vpsnetwork.hibex.co/v<MAJOR.MINOR>/standards/<arquivo-da-área>#<id-em-minúsculas>`.

#### Scenario: Link de uma regra de endereçamento
- **WHEN** o arquivo declara `standard = "0.1"` e viola SIVN-ADDR-002
- **THEN** a falha traz o link `https://vpsnetwork.hibex.co/v0.1/standards/addressing#sivn-addr-002`

### Requirement: Saída em JSON
Com a opção `--json`, o sistema DEVE (SHALL) escrever na saída padrão um único documento JSON
com: a versão da norma, o caminho do arquivo, os erros de estrutura, um resultado por regra
verificada (ID, nível, sujeito, mensagem e link), o resultado geral e as contagens. Nada além
desse documento DEVE ir para a saída padrão.

#### Scenario: JSON de um arquivo com falha
- **WHEN** a pessoa roda `validate --json` num arquivo que viola SIVN-ROLE-002
- **THEN** a saída padrão é um JSON válido com um resultado de `SIVN-ROLE-002` no nível de falha e o resultado geral não conforme

### Requirement: Códigos de saída
O sistema DEVE (SHALL) sair com o código `0` quando o arquivo é conforme (mesmo com avisos),
`1` quando há falha de regra e `2` quando o arquivo não pôde ser lido, tem erro de estrutura ou
o uso do comando está errado. Com a opção `--strict`, avisos DEVEM fazer o comando sair com `1`.

#### Scenario: Conforme com aviso
- **WHEN** o arquivo não tem falhas e tem um nó pendente de bootstrap
- **THEN** o comando sai com o código 0

#### Scenario: Estrito
- **WHEN** o mesmo arquivo é validado com `--strict`
- **THEN** o comando sai com o código 1

#### Scenario: Erro de estrutura
- **WHEN** o arquivo tem um campo não previsto
- **THEN** o comando sai com o código 2

#### Scenario: Falha de regra
- **WHEN** o arquivo viola SIVN-ADDR-004
- **THEN** o comando sai com o código 1
