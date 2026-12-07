"""Regras de endereçamento (área ADDR)."""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Iterator
from ipaddress import IPv4Address, IPv4Network, ip_network

from hibex_sivn.definition.model import Definition
from hibex_sivn.rules.base import Finding, fail, warn
from hibex_sivn.rules.v0_1 import registry

ROLE_OCTET = {"web": 1, "db": 2, "backup": 3}
KIND_OCTET = {"person": 1, "automation": 2}
KIND_LABEL = {"person": "pessoas", "automation": "automação"}

# Faixas que o Docker usa por padrão para as suas redes (nota da SIVN-ADDR-005).
DOCKER_DEFAULT_RANGES = (
    *(IPv4Network(f"172.{n}.0.0/16") for n in range(17, 32)),
    IPv4Network("192.168.0.0/16"),
)


def _network(cidr: str) -> IPv4Network:
    """Interpreta a faixa sem exigir bits de host zerados (o formato já veio do esquema)."""
    network = ip_network(cidr, strict=False)
    assert isinstance(network, IPv4Network)
    return network


def _valid_slash16(cidr: str) -> IPv4Network | None:
    network = _network(cidr)
    if network.prefixlen != 16 or str(network) != cidr:
        return None
    return network


def _block(network: IPv4Network, octet: int) -> str:
    first, second = str(network.network_address).split(".")[:2]
    return f"{first}.{second}.{octet}.x"


def _octets(
    name: str, address: IPv4Address, network: IPv4Network, octet: int, label: str
) -> Iterator[Finding]:
    """Checa o terceiro octeto (papel ou tipo) e o último octeto (1 a 254) de um endereço."""
    third, last = address.packed[2], address.packed[3]
    if third != octet:
        yield fail(
            name,
            f"{label} exige um endereço na faixa {_block(network, octet)}; declarado: {address}",
        )
    if not 1 <= last <= 254:
        yield fail(name, f"o último octeto de {address} deve estar entre 1 e 254")


@registry.rule("SIVN-ADDR-001", "addressing")
def workload_range(definition: Definition) -> Iterator[Finding]:
    network = _valid_slash16(definition.network.workload_cidr)
    if network is None:
        yield fail(
            "rede",
            "workload_cidr deve ser uma rede /16 sem bits de host (como 10.50.0.0/16); "
            f"declarado: {definition.network.workload_cidr}",
        )
        return
    for node in definition.nodes.values():
        if node.vpn_ip not in network:
            yield fail(
                node.name, f"o endereço {node.vpn_ip} está fora da faixa de workloads {network}"
            )


@registry.rule("SIVN-ADDR-002", "addressing")
def node_octets(definition: Definition) -> Iterator[Finding]:
    network = _valid_slash16(definition.network.workload_cidr)
    if network is None:
        return  # A SIVN-ADDR-001 já aponta a faixa inválida.
    for node in definition.nodes.values():
        if node.vpn_ip in network:  # Fora da faixa, quem aponta é a SIVN-ADDR-001.
            label = f"o papel {node.role}"
            yield from _octets(node.name, node.vpn_ip, network, ROLE_OCTET[node.role], label)


@registry.rule("SIVN-ADDR-003", "addressing")
def operator_addresses(definition: Definition) -> Iterator[Finding]:
    cidr = definition.network.operator_cidr
    network = _valid_slash16(cidr)
    if network is None:
        yield fail(
            "rede",
            "operator_cidr deve ser uma rede /16 sem bits de host (como 172.16.0.0/16); "
            f"declarado: {cidr}",
        )
        return
    for operator in definition.operators.values():
        if operator.vpn_ip not in network:
            yield fail(
                operator.name,
                f"o endereço {operator.vpn_ip} está fora da faixa de operadores {network}",
            )
            continue
        label = f"o tipo {operator.kind} ({KIND_LABEL[operator.kind]})"
        yield from _octets(
            operator.name, operator.vpn_ip, network, KIND_OCTET[operator.kind], label
        )


@registry.rule("SIVN-ADDR-004", "addressing")
def unique_addresses(definition: Definition) -> Iterator[Finding]:
    holders: dict[IPv4Address, list[str]] = defaultdict(list)
    for node in definition.nodes.values():
        holders[node.vpn_ip].append(node.name)
    for operator in definition.operators.values():
        holders[operator.vpn_ip].append(operator.name)
    for address, names in holders.items():
        if len(names) > 1:
            yield fail(", ".join(names), f"o endereço {address} é usado por {_and(names)}")


@registry.rule("SIVN-ADDR-005", "addressing")
def ranges_do_not_overlap(definition: Definition) -> Iterator[Finding]:
    workload = _network(definition.network.workload_cidr)
    operator = _network(definition.network.operator_cidr)
    if workload.overlaps(operator):
        yield fail(
            "rede",
            f"as faixas de workloads ({workload}) e de operadores ({operator}) se sobrepõem",
        )
    for field, network in (("workload_cidr", workload), ("operator_cidr", operator)):
        for docker in DOCKER_DEFAULT_RANGES:
            if network.overlaps(docker):
                yield warn(
                    "rede",
                    f"{field} ({network}) se sobrepõe à faixa padrão do Docker {docker}; "
                    "isso pode conflitar com as redes dos containers",
                )
                break


def _and(names: list[str]) -> str:
    return names[0] if len(names) == 1 else ", ".join(names[:-1]) + " e " + names[-1]
