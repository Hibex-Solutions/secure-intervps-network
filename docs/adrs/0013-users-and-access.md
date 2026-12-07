# ADR-0013 — Usuários e acesso

- **Situação:** aceita
- **Data:** 2026-12-06
- **Decisões da visão:** D24 (seção 8.4 de [`docs/product/vision.md`](../product/vision.md))

## Contexto

Cada provedor entrega a VPS com um usuário diferente (`root`, `ubuntu`, `admin`...), muitas
vezes com senha ou sudo sem restrição. O padrão precisa de nomes previsíveis, de separação entre
administrar, implantar e ler backups, e de saber quem fez o quê quando há mais de uma pessoa
administrando.

## Decisão

1. **`admin-user`**: conta de **emergência e de bootstrap**, com sudo, em todos os nós. A chave
   fica no cofre da equipe e não é usada no dia a dia.
2. **`admin-<nome>`**: uma conta com sudo **por pessoa** administradora (por exemplo,
   `admin-maria`), em todos os nós, gerada a partir dos operadores declarados no
   `sivn-network.toml`.
3. **`deploy-user`**: **exclusivo para deploy** (Kamal), nos nós web e db; grupo `docker`, sem
   sudo.
4. **`backup-user`**: nos nós db, somente leitura dos backups, via `rrsync -ro`, com a chave
   restrita ao endereço dos nós backup e sem shell interativo.
5. Todo acesso SSH **DEVE** ser por chave, **somente pela VPN** e **somente a partir de
   operadores**, exceto o `backup-user`, que aceita só os nós backup.
6. O login de `root` e do usuário padrão do provedor **DEVE** ficar bloqueado depois do
   bootstrap.
7. A norma declara: **pertencer ao grupo `docker` equivale a ter root**. Separar o
   `deploy-user` é uma separação de responsabilidade, não uma barreira de segurança.

## Alternativas consideradas

- **Um `admin-user` compartilhado para o dia a dia**: ninguém sabe quem fez o quê, e o
  desligamento de uma pessoa exige trocar a chave de todo mundo.
- **Usar o usuário padrão do provedor** (como o `ubuntu` do rascunho anterior): o nome varia
  entre provedores e mistura operação com deploy.
- **`deploy-user` sem grupo `docker`, com sudo restrito**: o Kamal precisa falar com o Docker;
  o resultado seria equivalente, com mais complexidade.

## Consequências

- O runbook de saída de operador remove o peer e a conta `admin-<nome>` de todos os nós.
- A remoção automática de contas de administrador só acontece com confirmação explícita, para
  que um erro no arquivo não tranque a equipe para fora.
- O `diagnose` verifica contas, chaves, grupos, sudo e a configuração do `sshd`.

## Referências

- [ADR-0011](0011-firewall-and-exposure.md) — exposição
- [ADR-0017](0017-backup.md) — backup
