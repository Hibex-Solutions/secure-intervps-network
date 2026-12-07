# definition-file Specification

## Purpose

Define o formato do arquivo de definição `sivn-network.toml` e as verificações que podem ser
feitas só com ele: a estrutura do arquivo e as regras da norma que se aplicam ao arquivo de
definição.

## Requirements

### Requirement: Leitura do arquivo TOML
O sistema DEVE (SHALL) ler o arquivo de definição como TOML e, quando o conteúdo não for TOML
válido, recusar o arquivo com um erro de leitura que indique a linha e a coluna do problema,
sem avaliar a estrutura nem as regras.

#### Scenario: TOML inválido
- **WHEN** o arquivo contém `role = "web` sem fechar as aspas
- **THEN** o sistema informa um erro de leitura com a linha e a coluna
- **AND** nenhuma regra da norma é avaliada

### Requirement: Versão da norma declarada
O sistema DEVE (SHALL) exigir o campo `standard`, no formato `MAJOR.MINOR`, e recusar um arquivo
que declare uma versão da norma que o sistema não conhece.

#### Scenario: Versão conhecida
- **WHEN** o arquivo declara `standard = "0.1"`
- **THEN** o sistema avalia o arquivo pelas regras da norma 0.1

#### Scenario: Versão desconhecida
- **WHEN** o arquivo declara `standard = "9.0"`
- **THEN** o sistema recusa o arquivo com um erro de estrutura que informa as versões conhecidas

#### Scenario: Versão ausente
- **WHEN** o arquivo não tem o campo `standard`
- **THEN** o sistema recusa o arquivo com um erro de estrutura no campo `standard`

### Requirement: Esquema como fonte da estrutura
O sistema DEVE (SHALL) validar a estrutura do arquivo contra o esquema publicado em
`eng/schemas/sivn-network.schema.json`, e cada erro de estrutura DEVE indicar o caminho do campo
(por exemplo, `nodes.db-01.services[0].port`) e o motivo.

#### Scenario: Campo obrigatório ausente
- **WHEN** o nó `web-01` não tem `vpn_ip`
- **THEN** o sistema informa um erro de estrutura no caminho `nodes.web-01.vpn_ip`

#### Scenario: Tipo errado
- **WHEN** um serviço declara `port = "5432"` como texto
- **THEN** o sistema informa um erro de estrutura no caminho do campo `port`, dizendo que o valor deve ser um número inteiro

#### Scenario: Erro de estrutura interrompe as regras
- **WHEN** o arquivo tem qualquer erro de estrutura
- **THEN** o sistema informa todos os erros de estrutura encontrados
- **AND** não avalia as regras da norma

### Requirement: Campos desconhecidos são recusados
O sistema DEVE (SHALL) recusar qualquer campo que o esquema não preveja, em qualquer nível do
arquivo, para que um erro de digitação não seja ignorado em silêncio e para que o arquivo não
tenha onde guardar uma chave privada (SIVN-WG-009).

#### Scenario: Erro de digitação
- **WHEN** um serviço declara `alow_roles = ["web"]`
- **THEN** o sistema informa um erro de estrutura dizendo que o campo `alow_roles` não é previsto

#### Scenario: Campo de chave privada
- **WHEN** um nó declara `wg_private_key = "..."`
- **THEN** o sistema recusa o arquivo com um erro de estrutura nesse campo

### Requirement: Seção de rede
O sistema DEVE (SHALL) exigir a seção `[network]` com `name`, `workload_cidr` e `operator_cidr`,
aceitar `wg_port` opcional com valor padrão 51820 e não aceitar um campo para o nome da
interface, que é fixo pela norma (SIVN-WG-001).

#### Scenario: Porta padrão
- **WHEN** a seção `[network]` não declara `wg_port`
- **THEN** o sistema considera a porta 51820

#### Scenario: Interface configurada
- **WHEN** a seção `[network]` declara `wg_interface = "wg0"`
- **THEN** o sistema recusa o campo como não previsto

### Requirement: Nós
O sistema DEVE (SHALL) aceitar os nós como tabelas `[nodes.<nome>]`, com `role`, `public_ip` e
`vpn_ip` obrigatórios e `wg_public_key` e `description` opcionais. O nome do nó DEVE seguir o
formato de hostname: letras minúsculas, números e hífen, começando e terminando por letra ou
número, com até 63 caracteres.

#### Scenario: Nome de nó inválido
- **WHEN** o arquivo declara `[nodes.Web_01]`
- **THEN** o sistema informa um erro de estrutura dizendo que o nome do nó não é um hostname válido

#### Scenario: Papel fora da lista
- **WHEN** um nó declara `role = "cache"`
- **THEN** o sistema informa um erro de estrutura com os papéis aceitos: `web`, `db` e `backup`

### Requirement: Chave pública pendente
O sistema DEVE (SHALL) aceitar um nó ou um operador sem `wg_public_key` e informar um aviso de
peer pendente de bootstrap, sem tratar a ausência como falha. Quando presente, a chave DEVE ser
uma chave WireGuard válida (32 bytes em base64), e uma mesma chave não DEVE aparecer em dois
peers.

#### Scenario: Nó sem chave
- **WHEN** o nó `backup-01` não declara `wg_public_key`
- **THEN** o sistema informa um aviso dizendo que `backup-01` está pendente de bootstrap
- **AND** o aviso não torna o arquivo não conforme

#### Scenario: Chave mal formada
- **WHEN** um nó declara `wg_public_key = "abc"`
- **THEN** o sistema informa um erro de estrutura no campo `wg_public_key`

#### Scenario: Chave repetida
- **WHEN** dois peers declaram a mesma `wg_public_key`
- **THEN** o sistema informa uma falha que cita os dois peers

### Requirement: Serviços de banco
O sistema DEVE (SHALL) aceitar serviços como `[[nodes.<nome>.services]]` somente em nós `db`, com
`name`, `port` (1 a 65535) e `allow_roles` obrigatórios, `protocol` opcional (`tcp` ou `udp`,
padrão `tcp`) e `allow_operators` opcional (padrão `false`), conforme
SIVN-FW-006.

#### Scenario: Serviço em nó web
- **WHEN** um nó `web` declara um serviço
- **THEN** o sistema informa uma falha de SIVN-FW-006 dizendo que serviços de banco só existem em nós `db`

#### Scenario: Padrões do serviço
- **WHEN** um serviço não declara `protocol` nem `allow_operators`
- **THEN** o sistema considera `protocol = "tcp"` e `allow_operators = false`

#### Scenario: Papel de origem inválido
- **WHEN** um serviço declara `allow_roles = ["cache"]`
- **THEN** o sistema informa um erro de estrutura com os papéis aceitos

### Requirement: Operadores
O sistema DEVE (SHALL) aceitar os operadores como tabelas `[operators.<nome>]`, com `kind`
(`person` ou `automation`) e `vpn_ip` obrigatórios e `wg_public_key` opcional. O nome DEVE seguir
o formato de nome de usuário Linux (letras minúsculas, números e hífen, começando por letra),
com até 26 caracteres, para caber na conta `admin-<nome>`.

#### Scenario: Nome longo demais
- **WHEN** o arquivo declara um operador com nome de 27 caracteres
- **THEN** o sistema informa um erro de estrutura dizendo que o nome tem mais de 26 caracteres

#### Scenario: Tipo de operador inválido
- **WHEN** um operador declara `kind = "bot"`
- **THEN** o sistema informa um erro de estrutura com os tipos aceitos: `person` e `automation`

### Requirement: Retenção de backup
O sistema DEVE (SHALL) aceitar a seção opcional `[backup]` com `db_retention` e
`central_retention`, cada uma com `daily`, `weekly`, `monthly` e `yearly` inteiros positivos, e
DEVE considerar 7, 5, 12 e 5 para cada nível ausente, conforme
SIVN-BKP-008.

#### Scenario: Seção ausente
- **WHEN** o arquivo não tem a seção `[backup]`
- **THEN** o sistema considera 7 diários, 5 semanais, 12 mensais e 5 anuais para os nós db e para o nó backup

#### Scenario: Valor não positivo
- **WHEN** `db_retention` declara `daily = 0`
- **THEN** o sistema informa um erro de estrutura no campo `backup.db_retention.daily`

### Requirement: Regras de papel
O sistema DEVE (SHALL) verificar SIVN-ROLE-001
e SIVN-ROLE-002 e informar cada falha
com o ID da regra.

#### Scenario: Papel faltando
- **WHEN** o arquivo não declara nenhum nó `backup`
- **THEN** o sistema informa uma falha de SIVN-ROLE-002 dizendo que falta um nó `backup`

#### Scenario: Rede mínima completa
- **WHEN** o arquivo declara um nó de cada papel
- **THEN** SIVN-ROLE-001 e SIVN-ROLE-002 são informadas como cumpridas

### Requirement: Regras de endereçamento
O sistema DEVE (SHALL) verificar SIVN-ADDR-001
a SIVN-ADDR-005 e informar cada
falha com o ID da regra e o nó ou operador envolvido. A parte "NÃO DEVERIA" da SIVN-ADDR-005
DEVE gerar aviso, não falha, e o sistema DEVE checar a sobreposição com as faixas padrão do
Docker.

#### Scenario: Faixa não é /16
- **WHEN** `workload_cidr = "10.50.0.0/24"`
- **THEN** o sistema informa uma falha de SIVN-ADDR-001

#### Scenario: Octeto do papel errado
- **WHEN** o nó `db-01`, de papel `db`, declara `vpn_ip = "10.50.1.5"`
- **THEN** o sistema informa uma falha de SIVN-ADDR-002 que cita `db-01` e a faixa esperada `10.50.2.x`

#### Scenario: Octeto do tipo de operador errado
- **WHEN** um operador `automation` declara `vpn_ip = "172.16.1.9"`
- **THEN** o sistema informa uma falha de SIVN-ADDR-003 que cita o operador e a faixa esperada `172.16.2.x`

#### Scenario: Endereço repetido
- **WHEN** um nó e um operador declaram o mesmo `vpn_ip`
- **THEN** o sistema informa uma falha de SIVN-ADDR-004 que cita os dois

#### Scenario: Faixas sobrepostas
- **WHEN** `workload_cidr` e `operator_cidr` se sobrepõem
- **THEN** o sistema informa uma falha de SIVN-ADDR-005

#### Scenario: Sobreposição com o Docker
- **WHEN** `operator_cidr = "172.17.0.0/16"`
- **THEN** o sistema informa um aviso de SIVN-ADDR-005 sobre a faixa padrão do Docker

### Requirement: Regras de retenção
O sistema DEVE (SHALL) verificar SIVN-BKP-009,
comparando nível a nível a retenção do nó backup com a dos nós db.

#### Scenario: Nó backup retém menos
- **WHEN** `central_retention.monthly = 6` e `db_retention.monthly = 12`
- **THEN** o sistema informa uma falha de SIVN-BKP-009 que cita o nível `monthly`

### Requirement: Lista das regras verificadas
O sistema DEVE (SHALL) informar, para a versão da norma declarada, quais regras ele verifica no
arquivo, e cada regra verificada DEVE aparecer no resultado como cumprida, com falha ou com
aviso.

#### Scenario: Arquivo conforme
- **WHEN** o arquivo cumpre todas as regras verificadas
- **THEN** o resultado lista cada uma delas como cumprida
