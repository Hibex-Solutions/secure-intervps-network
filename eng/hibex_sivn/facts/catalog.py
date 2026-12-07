"""Catálogo dos fatos do nó, por área (design §2 da mudança node-spikes).

Este módulo é a ÚNICA lista dos comandos que o coletor pode executar: o executor recusa
qualquer outro. Todos são consultas; nenhum altera o sistema. Ao acrescentar um comando, use só
subcomandos de leitura (o teste `test_facts_catalog` confere isso).
"""

from __future__ import annotations

from dataclasses import dataclass

OK = frozenset({0})
# `systemctl is-enabled` sai com 1 para unidade desativada; `is-active`, com 3 para inativa e 4
# para unidade inexistente. `dpkg-query -W` sai com 1 quando algum pacote não está instalado.
SYSTEMCTL_CODES = frozenset({0, 1, 3, 4})
DPKG_CODES = frozenset({0, 1})
CLOUD_INIT_CODES = frozenset({0, 1, 2})


@dataclass(frozen=True)
class Command:
    argv: tuple[str, ...]
    needs_root: bool = False
    ok_codes: frozenset[int] = OK


@dataclass(frozen=True)
class File:
    path: str


@dataclass(frozen=True)
class Dir:
    """Só os nomes das entradas, nunca o conteúdo."""

    path: str


@dataclass(frozen=True)
class DirFiles:
    """O conteúdo de cada arquivo do diretório."""

    path: str


@dataclass(frozen=True)
class Exists:
    path: str


Source = Command | File | Dir | DirFiles | Exists

PACKAGES = (
    "openssh-server",
    "ufw",
    "nftables",
    "iptables",
    "wireguard-tools",
    "unattended-upgrades",
    "chrony",
    "systemd-timesyncd",
    "docker-ce",
    "docker.io",
    "cloud-init",
    "python3",
)
SERVICES = (
    "ssh",
    "ufw",
    "docker",
    "unattended-upgrades",
    "chrony",
    "systemd-timesyncd",
    "wg-quick@sivn0",
)
SYSCTLS = (
    "net/ipv4/ip_forward",
    "net/ipv6/conf/all/forwarding",
    "net/ipv4/conf/all/rp_filter",
    "net/ipv4/conf/default/rp_filter",
)


def _services() -> dict[str, Source]:
    facts: dict[str, Source] = {}
    for unit in SERVICES:
        facts[f"{unit}.enabled"] = Command(
            ("systemctl", "is-enabled", unit), ok_codes=SYSTEMCTL_CODES
        )
        facts[f"{unit}.active"] = Command(
            ("systemctl", "is-active", unit), ok_codes=SYSTEMCTL_CODES
        )
    return facts


CATALOG: dict[str, dict[str, Source]] = {
    "os": {
        "os-release": File("/etc/os-release"),
        "kernel": Command(("uname", "-r")),
    },
    "packages": {
        "dpkg": Command(
            ("dpkg-query", "-W", r"-f=${Package}\t${Version}\t${db:Status-Abbrev}\n", *PACKAGES),
            ok_codes=DPKG_CODES,
        ),
    },
    "services": _services(),
    "users": {
        "passwd": File("/etc/passwd"),
        "group": File("/etc/group"),
        "sudoers.d": DirFiles("/etc/sudoers.d"),
    },
    "ssh": {
        "effective-config": Command(("sshd", "-T"), needs_root=True),
        "config.d": Dir("/etc/ssh/sshd_config.d"),
        "etc-ssh": Dir("/etc/ssh"),
    },
    "firewall": {
        "ufw-status": Command(("ufw", "status", "verbose"), needs_root=True),
        "nft-ruleset": Command(("nft", "list", "ruleset"), needs_root=True),
        "iptables-save": Command(("iptables-save",), needs_root=True),
        "ip6tables-save": Command(("ip6tables-save",), needs_root=True),
        "iptables-version": Command(("iptables", "-V")),
    },
    "docker": {
        "version": Command(("docker", "version", "--format", "{{json .}}")),
        "info": Command(("docker", "info", "--format", "{{json .}}")),
        "daemon.json": File("/etc/docker/daemon.json"),
    },
    "kernel": {name: File(f"/proc/sys/{name}") for name in SYSCTLS},
    "time": {
        "timedatectl": Command(("timedatectl", "show")),
    },
    "updates": {
        "20auto-upgrades": File("/etc/apt/apt.conf.d/20auto-upgrades"),
        "apt-timers": Command(
            (
                "systemctl",
                "list-timers",
                "--all",
                "--no-pager",
                "apt-daily.timer",
                "apt-daily-upgrade.timer",
            ),
            ok_codes=SYSTEMCTL_CODES,
        ),
        "reboot-required": Exists("/var/run/reboot-required"),
    },
    "network": {
        "addresses": Command(("ip", "-j", "addr")),
        "routes": Command(("ip", "-j", "route")),
        "listening": Command(("ss", "-tulpnH")),
    },
    "wireguard": {
        "interfaces": Command(("wg", "show", "interfaces"), needs_root=True),
        "listen-port": Command(("wg", "show", "all", "listen-port"), needs_root=True),
        "allowed-ips": Command(("wg", "show", "all", "allowed-ips"), needs_root=True),
        "etc-wireguard": Dir("/etc/wireguard"),
    },
    "cloud_init": {
        "status": Command(("cloud-init", "status", "--format", "json"), ok_codes=CLOUD_INIT_CODES),
        "cloud.cfg.d": Dir("/etc/cloud/cloud.cfg.d"),
    },
}

QUERY_COMMANDS: frozenset[tuple[str, ...]] = frozenset(
    source.argv
    for area in CATALOG.values()
    for source in area.values()
    if isinstance(source, Command)
)
