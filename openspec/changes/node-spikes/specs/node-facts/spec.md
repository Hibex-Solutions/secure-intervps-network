# Spec Delta

## Purpose

Define o coletor de fatos do nó: o comando que lê, sem alterar nada, o estado de um nó (sistema,
usuários, SSH, firewall, Docker, rede e afins) e o escreve num JSON anonimizado, base da
verificação das regras da norma no nó.

## ADDED Requirements

### Requirement: Invocação
O sistema DEVE (SHALL) oferecer o subcomando `facts`, executável como
`python3 -m hibex_sivn facts`, que roda no próprio nó, usa só a biblioteca padrão do Python 3.11
ou mais recente e escreve o JSON na saída padrão ou, com `--output ARQUIVO`, no arquivo indicado.

#### Scenario: Saída padrão
- **WHEN** a pessoa roda `python3 -m hibex_sivn facts` num nó
- **THEN** a saída padrão é um único documento JSON válido

#### Scenario: Arquivo de saída
- **WHEN** a pessoa roda `facts --output fatos.json`
- **THEN** o JSON é escrito em `fatos.json` e nada é escrito na saída padrão

### Requirement: Somente leitura
O coletor NÃO DEVE (SHALL NOT) alterar arquivos, serviços, pacotes, usuários, regras de firewall
ou parâmetros do kernel. Ele DEVE executar apenas comandos de uma lista fixa de comandos de
consulta, declarada no código, e ler arquivos sem abri-los para escrita.

#### Scenario: Comando fora da lista
- **WHEN** o código do coletor tenta executar um comando que não está na lista de comandos de consulta
- **THEN** a execução é recusada antes de começar

#### Scenario: Lista revisável
- **WHEN** alguém revisa o coletor
- **THEN** todos os comandos que ele pode executar aparecem numa única lista no código

### Requirement: Fatos indisponíveis
O coletor DEVE (SHALL) produzir o JSON mesmo quando um fato não puder ser obtido, registrando
nesse fato o motivo: comando não encontrado, permissão insuficiente, tempo esgotado ou erro do
comando. Cada comando DEVE ter um tempo-limite, para que o coletor nunca fique preso.

#### Scenario: Docker ausente
- **WHEN** o nó não tem o Docker instalado
- **THEN** os fatos do Docker aparecem como indisponíveis, com o motivo "comando não encontrado"
- **AND** o comando termina com o código 0

#### Scenario: Sem root
- **WHEN** a pessoa roda o coletor sem privilégios de root
- **THEN** os fatos que exigem root aparecem como indisponíveis por permissão insuficiente
- **AND** um aviso na saída de erro recomenda rodar com `sudo`

#### Scenario: Comando travado
- **WHEN** um comando passa do tempo-limite
- **THEN** o fato aparece como indisponível por tempo esgotado e o coletor segue para o próximo

### Requirement: Anonimização
O JSON NÃO DEVE (SHALL NOT) conter endereços IP públicos, endereços MAC, o hostname real, nomes de
contas de pessoas nem material de chaves. IPs públicos DEVEM ser trocados de forma consistente por
endereços de documentação (o mesmo IP vira sempre o mesmo substituto); endereços privados e de
loopback PODEM ficar. Chaves só podem aparecer como presença ou ausência.

#### Scenario: IP público
- **WHEN** a saída de um comando contém o IP público do nó em dois fatos diferentes
- **THEN** os dois fatos mostram o mesmo endereço de documentação no lugar dele

#### Scenario: Conta de pessoa
- **WHEN** o nó tem a conta `admin-maria`
- **THEN** o JSON mostra a conta com um nome substituto, como `admin-person-1`, e mantém as contas previstas pela norma e as do sistema

#### Scenario: Chave
- **WHEN** o nó tem chaves de host do SSH e uma chave privada do WireGuard
- **THEN** o JSON informa só que elas existem, sem o conteúdo de nenhuma chave, pública ou privada

### Requirement: Formato do JSON
O JSON DEVE (SHALL) trazer a versão do formato, a versão do ferramental, a data e hora UTC da
coleta, um rótulo de ambiente informado pela pessoa (opção `--label`, como
`ovhcloud-public-cloud`) e os fatos agrupados por área. Cada fato DEVE registrar a fonte (comando
ou arquivo), a situação (obtido ou indisponível, com o motivo) e o conteúdo obtido.

#### Scenario: Rótulo de ambiente
- **WHEN** a pessoa roda `facts --label vm-local`
- **THEN** o JSON traz o rótulo `vm-local` junto da data e hora UTC da coleta

#### Scenario: Fonte de cada fato
- **WHEN** um fato vem da saída de `sshd -T`
- **THEN** o fato registra o comando `sshd -T` como fonte, a situação e a saída anonimizada

### Requirement: Códigos de saída
O comando DEVE (SHALL) sair com o código `0` quando produz o JSON, mesmo com fatos
indisponíveis, e com `2` quando não consegue escrever a saída ou quando o uso do comando está
errado.

#### Scenario: Arquivo de saída sem permissão
- **WHEN** o arquivo indicado em `--output` não pode ser escrito
- **THEN** o comando informa o erro e sai com o código 2
