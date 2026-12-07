# ADR-0017 — Backup: pull centralizado, retenção e cópia externa com restic

- **Situação:** aceita
- **Data:** 2026-12-06
- **Decisões da visão:** D6, D16 e D26 (seção 8.6 de [`docs/product/vision.md`](../product/vision.md))

## Contexto

Os bancos ficam nos nós db. Backup guardado só na mesma máquina do banco se perde junto com
ela. O rascunho anterior (HBX-INF-001) já propunha que cada aplicação gerasse seus backups no
nó db e que uma máquina central os buscasse e os copiasse cifrados para um Google Drive, com
`rclone sync`. Esse desenho deixava dois riscos registrados: o destino externo preso a um
serviço, e uma máquina central comprometida podendo apagar a cópia externa, porque um espelho
propaga exclusões.

## Decisão

1. **Contrato com as aplicações:** cada aplicação gera os backups dos seus bancos no nó db,
   em `/backups/{app}/{banco}/{daily,weekly,monthly,yearly}/`, com arquivos imutáveis, nomes
   com data e hora UTC, escrita em `.partial` renomeada ao terminar e um `.sha256` por arquivo.
   O formato é da norma; a rotina é da aplicação.
2. **Dois perfis:** A (snapshot completo e autossuficiente) e B (cadeia incremental com logs
   contínuos), com exemplos por tecnologia na norma.
3. **Pull centralizado:** o nó backup busca os arquivos com `rsync` somente leitura, pelo
   `backup-user`, só pela VPN. Os nós db nunca escrevem no nó backup.
4. **Retenção padrão:** 7 diários, 5 semanais, 12 mensais e 5 anuais. O nó backup **DEVE**
   reter igual ou mais que os nós db.
5. **Cópia externa (3-2-1) com restic**, em **qualquer destino** que ele suporte (S3, B2, SFTP,
   remotos do rclone). O modo **só-acréscimo** (rest-server `--append-only` ou bucket com
   object lock) é **recomendado**, para que um nó backup comprometido não consiga apagar a cópia
   externa.
6. **Verificação:** integridade pelo `.sha256` e atraso por banco, no nó backup; `restic check`
   na cópia externa.
7. **Restauração testada:** runbook de restauração e de recuperação de desastres, com teste
   periódico em instância descartável e registro de data, duração e responsável.
8. **Fora da v1:** alerta ativo de falha de backup. A verificação registra em log.

## Alternativas consideradas

- **`rclone sync` com crypt (rascunho anterior)**: simples, mas o espelho propaga exclusões.
- **borg**: excelente deduplicação, mas exige servidor borg ou SSH do outro lado, o que não é
  agnóstico de destino.
- **Push dos nós db para o nó backup**: daria a cada nó db acesso de escrita à central.
- **Destino externo fixo (Google Drive)**: prende a equipe a um serviço.

## Consequências

- A remoção de um nó db só acontece depois de um backup final puxado e conferido no nó backup
  ([ADR-0018](0018-user-infrastructure-repository.md)).
- As senhas do restic ficam no cofre da equipe, nunca no repositório.
- **Ponto a validar:** as opções de só-acréscimo por tipo de destino.

## Referências

- <https://restic.readthedocs.io>
- [ADR-0013](0013-users-and-access.md) — `backup-user`
