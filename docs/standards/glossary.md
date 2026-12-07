# Glossário

Termos com sentido específico na norma. Quando uma regra usa um destes termos, vale o sentido
daqui.

## Termos normativos

Os termos seguem a [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119), em português, e só têm
este sentido quando aparecem **em maiúsculas**.

| Termo | RFC 2119 | Sentido |
|---|---|---|
| **DEVE** | MUST | Exigência absoluta. Não cumprir quebra a conformidade |
| **NÃO DEVE** | MUST NOT | Proibição absoluta. Não cumprir quebra a conformidade |
| **DEVERIA** | SHOULD | Recomendação forte. Pode haver motivo válido para não seguir, desde que as consequências sejam entendidas e aceitas; não quebra a conformidade |
| **NÃO DEVERIA** | SHOULD NOT | Desaconselhamento forte, com a mesma ressalva de **DEVERIA** |
| **PODE** | MAY | Permissão. Seguir ou não é escolha de quem adota |

## Termos da norma

- **Arquivo de definição:** O `sivn-network.toml`. Descreve a rede inteira: nós, estações,
  serviços de banco, faixas de endereços e retenção. Fica no repositório de infraestrutura de
  quem adota.
- **Área:** Um conjunto de regras sobre um tema, com sigla própria no ID (`FW`, `BKP`...) e um
  arquivo nesta pasta.
- **Automação:** Uma estação que não é uma pessoa, como um runner de CI que faz deploy. Tem
  endereço na faixa de automação.
- **Contrato:** Tipo de regra que fixa um nome, caminho, faixa ou escolha que precisa ser
  exatamente aquele, porque outras peças dependem dele.
- **Cópia externa:** A cópia dos backups fora das VPS da rede, feita a partir do nó backup.
- **Estação:** A máquina de um operador (pessoa ou automação) que participa da rede como peer
  WireGuard. Não é um nó.
- **Faixa de operadores:** A rede `/16` dos endereços das estações (`operator_cidr`, padrão
  `172.16.0.0/16`).
- **Faixa de workloads:** A rede `/16` dos endereços dos nós (`workload_cidr`, padrão
  `10.50.0.0/16`).
- **Nó:** Uma VPS da rede. Todo nó tem exatamente um papel e é peer WireGuard de todos os outros
  nós e de todas as estações.
- **Operador:** Quem administra a rede ou faz deploy nela: uma pessoa, com conta `admin-<nome>`,
  ou uma automação. Todo operador é declarado no arquivo de definição e acessa os nós a partir
  de uma estação.
- **Papel:** A função de um nó: `web`, `db` ou `backup`.
- **Peer:** Um participante do WireGuard, identificado por uma chave pública e um endereço.
- **Porta de banco:** Uma porta de um serviço de banco de dados num nó db, declarada por serviço
  no arquivo de definição.
- **Rede:** O conjunto formado pelo arquivo de definição, pelos nós e pelas estações declaradas.
- **Rede conforme:** Uma rede em que o arquivo de definição, todos os nós e todas as estações
  cumprem todas as regras **DEVE** e **NÃO DEVE** aplicáveis de uma versão da norma (veja o
  [README](README.md#conformidade)).
- **Resultado:** Tipo de regra que exige uma propriedade observável sem prescrever o mecanismo
  usado para obtê-la.
- **`sivn0`:** A interface WireGuard da rede, em nós e estações.
- **VPN:** A rede privada formada pela malha WireGuard. "Pela VPN" significa "pela interface
  `sivn0`".
