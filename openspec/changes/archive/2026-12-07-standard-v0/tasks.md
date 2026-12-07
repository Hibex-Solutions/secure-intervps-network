# Tasks

## 1. ADRs

- [x] 1.1 Escrever `docs/adrs/0021-standard-format.md` (design §1 a §3: contrato × resultado, anatomia da regra, conformidade, versão e numeração), com situação **proposta**, e verificar que tem todas as seções do modelo e cita a ADR-0004 como complementada
- [x] 1.2 Escrever `docs/adrs/0020-node-baseline.md` (os oito itens de `BASE` e as alternativas do design §4), com situação **proposta**, e verificar que tem todas as seções do modelo e aponta o spike das imagens de fábrica (visão §20) nas Consequências
- [x] 1.3 Acrescentar as ADRs 0020 e 0021 ao índice `docs/adrs/README.md` e verificar que todo arquivo `docs/adrs/0*.md` aparece no índice e todo link do índice existe

## 2. Estrutura da norma

- [x] 2.1 Reescrever `docs/standards/README.md` com o índice das oito áreas, como ler uma regra (design §2), a definição de conformidade e a política de versão (design §3), e verificar que todo link para arquivo de área resolve
- [x] 2.2 Escrever `docs/standards/glossary.md` (nó, papel, operador, estação, rede, arquivo de definição, peer, contrato, resultado, rede conforme e os termos DEVE, NÃO DEVE, DEVERIA, NÃO DEVERIA e PODE) e verificar que todo termo usado nas regras que tem sentido específico está definido

## 3. Áreas da norma

Cada arquivo segue a anatomia do design §2 e o rascunho do design §6, com o texto final das regras.

- [x] 3.1 Escrever `stack.md` (STACK-001 a 007) e `base.md` (BASE-001 a 008) e verificar que os IDs são sequenciais e cada regra tem os cinco metadados
- [x] 3.2 Escrever `roles.md` (ROLE-001 a 004) e `addressing.md` (ADDR-001 a 005) e verificar a mesma checagem da 3.1
- [x] 3.3 Escrever `wireguard.md` (WG-001 a 009) e `users.md` (USR-001 a 008) e verificar a mesma checagem da 3.1
- [x] 3.4 Escrever `firewall.md` (FW-001 a 011) e `backup.md` (BKP-001 a 014) e verificar a mesma checagem da 3.1
- [x] 3.5 Verificar que nenhum ID se repete entre arquivos, que todo título de regra é só o ID e que cada regra de resultado não cita mecanismo (`iptables`, `nftables`, `DOCKER-USER`, `AllowedIPs`, `sshd_config`) fora de notas

## 4. Documentos de apoio

- [x] 4.1 Atualizar `AGENTS.md` (estado do projeto e áreas da norma) e verificar que não contradiz as ADRs 0020 e 0021
- [x] 4.2 Registrar a norma 0.1.0 e as ADRs 0020 e 0021 em "[Não lançado]" do `CHANGELOG.md` e verificar que o formato segue o Keep a Changelog
- [x] 4.3 Verificar todos os links relativos e âncoras dos arquivos Markdown do repositório (0 quebrados) e rodar `openspec validate standard-v0`

## 5. Correção da ADR-0008

- [x] 5.1 Escrever `docs/adrs/0022-forwarding-with-docker.md`, que substitui o item 2 da ADR-0008 (o `ip_forward` desligado é incompatível com o Docker), marcar a substituição na ADR-0008, no índice de ADRs, na visão (§8.2 e D1) e na origem de SIVN-WG-007, e verificar que nenhum texto fora da ADR-0008 riscada ainda exige o `ip_forward` desligado

## Workflow follow-up

- O mantenedor revisa as regras e aceita as ADRs 0020 e 0021 (situação **aceita**) antes do merge.
- Commit em branch própria e pull request, pela proteção da `main`.
- Arquivar a mudança depois do merge.
