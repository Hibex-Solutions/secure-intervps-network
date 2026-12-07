# Runbooks

Esta pasta contém os **procedimentos operacionais** de uma rede SIVN: passo a passo para
executar numa situação concreta, cada um com **pré-requisitos**, **passos** e **verificação**.

> **Ainda vazia.** Os runbooks são uma das próximas mudanças planejadas
> ([visão, seção 21](../product/vision.md#21-próximos-passos)).

## O que entra aqui

Os runbooks do ciclo de vida da rede
([visão, seção 12](../product/vision.md#12-ciclo-de-vida-da-rede)):

- preparar um nó (bootstrap, network, lockdown);
- adicionar um nó;
- remover um nó (no caso de um nó db, só depois do backup final conferido no nó backup);
- entrada e saída de operadores;
- substituir um nó (recuperação de desastre);
- restaurar um backup e testar a restauração;
- atualizar a versão do SIVN.

## O que não entra

- O porquê de cada passo: fica nos [guias](../guides/README.md) e nas
  [ADRs](../adrs/README.md).
- As regras que o resultado precisa cumprir: ficam na [norma](../standards/README.md); o
  runbook termina com o `hibex-sivn diagnose` confirmando a conformidade.
