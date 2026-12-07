"""Modelo do arquivo de definição, já validado e com os valores padrão aplicados."""

from __future__ import annotations

from dataclasses import dataclass, field
from ipaddress import IPv4Address
from typing import Any


@dataclass(frozen=True)
class Service:
    name: str
    port: int
    protocol: str
    allow_roles: tuple[str, ...]
    allow_operators: bool


@dataclass(frozen=True)
class Node:
    name: str
    role: str
    public_ip: IPv4Address
    vpn_ip: IPv4Address
    wg_public_key: str | None = None
    description: str | None = None
    services: tuple[Service, ...] = ()


@dataclass(frozen=True)
class Operator:
    name: str
    kind: str
    vpn_ip: IPv4Address
    wg_public_key: str | None = None


@dataclass(frozen=True)
class Network:
    name: str
    workload_cidr: str
    operator_cidr: str
    wg_port: int


@dataclass(frozen=True)
class Retention:
    daily: int
    weekly: int
    monthly: int
    yearly: int

    LEVELS = ("daily", "weekly", "monthly", "yearly")


@dataclass(frozen=True)
class Definition:
    standard: str
    network: Network
    nodes: dict[str, Node] = field(default_factory=dict)
    operators: dict[str, Operator] = field(default_factory=dict)
    db_retention: Retention = Retention(7, 5, 12, 5)
    central_retention: Retention = Retention(7, 5, 12, 5)

    @classmethod
    def from_data(cls, data: dict[str, Any]) -> Definition:
        """Monta o modelo a partir de dados que já passaram pelo esquema, com padrões aplicados."""
        nodes = {
            name: Node(
                name=name,
                role=raw["role"],
                public_ip=IPv4Address(raw["public_ip"]),
                vpn_ip=IPv4Address(raw["vpn_ip"]),
                wg_public_key=raw.get("wg_public_key"),
                description=raw.get("description"),
                services=tuple(
                    Service(
                        name=svc["name"],
                        port=svc["port"],
                        protocol=svc["protocol"],
                        allow_roles=tuple(svc["allow_roles"]),
                        allow_operators=svc["allow_operators"],
                    )
                    for svc in raw.get("services", [])
                ),
            )
            for name, raw in data["nodes"].items()
        }
        operators = {
            name: Operator(
                name=name,
                kind=raw["kind"],
                vpn_ip=IPv4Address(raw["vpn_ip"]),
                wg_public_key=raw.get("wg_public_key"),
            )
            for name, raw in data["operators"].items()
        }
        net = data["network"]
        backup = data["backup"]
        return cls(
            standard=data["standard"],
            network=Network(
                name=net["name"],
                workload_cidr=net["workload_cidr"],
                operator_cidr=net["operator_cidr"],
                wg_port=net["wg_port"],
            ),
            nodes=nodes,
            operators=operators,
            db_retention=Retention(**backup["db_retention"]),
            central_retention=Retention(**backup["central_retention"]),
        )
