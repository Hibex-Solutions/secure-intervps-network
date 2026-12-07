"""Coletor de fatos do nó (spec `node-facts`): só leitura, saída anonimizada."""

from hibex_sivn.facts.collect import FORMAT_VERSION, collect

__all__ = ["FORMAT_VERSION", "collect"]
