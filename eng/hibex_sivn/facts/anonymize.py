"""Anonimização dos fatos (design §3 da mudança node-spikes).

Passada 1: descobre o que é sensível (hostname, contas de pessoas). Passada 2: troca, em todos os
textos do documento, IPs públicos, MACs, o hostname, as contas de pessoas e qualquer coisa com
formato de chave. O mesmo valor vira sempre o mesmo substituto.
"""

from __future__ import annotations

import ipaddress
import re
from dataclasses import dataclass, field
from typing import Any

# Contas previstas pela norma (área USR) e o usuário padrão das imagens Ubuntu ficam como estão.
KEEP_ACCOUNTS = frozenset({"admin-user", "deploy-user", "backup-user", "ubuntu", "nobody"})

IPV4 = re.compile(r"(?<![\d.])(\d{1,3}(?:\.\d{1,3}){3})(?![\d.])")
IPV6 = re.compile(r"(?<![0-9A-Fa-f:])((?:[0-9A-Fa-f]{0,4}:){2,7}[0-9A-Fa-f]{0,4})(?![0-9A-Fa-f:])")
MAC = re.compile(r"(?<![0-9A-Fa-f:])((?:[0-9A-Fa-f]{2}:){5}[0-9A-Fa-f]{2})(?![0-9A-Fa-f:])")
WG_KEY = re.compile(r"(?<![A-Za-z0-9+/])[A-Za-z0-9+/]{42}[AEIMQUYcgkosw048]=")
SSH_KEY = re.compile(
    r"\b(ssh-(?:rsa|ed25519|dss)|ecdsa-sha2-nistp\d+|sk-[\w@.-]+) AAAA[A-Za-z0-9+/=]+"
)

DOC_MAC_PREFIX = "00:00:5e:00:53:"
NEUTRAL_MACS = frozenset({"00:00:00:00:00:00", "ff:ff:ff:ff:ff:ff"})
DOC_IPV4_BLOCKS = ("203.0.113.", "198.51.100.", "192.0.2.")
HOST_PLACEHOLDER = "node-host"


def is_public_ip(text: str) -> bool:
    """Endereço roteável na internet (não privado, loopback, link-local, CGNAT ou documentação)."""
    try:
        return ipaddress.ip_address(text).is_global
    except ValueError:
        return False


def is_documentation_mac(mac: str) -> bool:
    mac = mac.lower()
    return mac in NEUTRAL_MACS or mac.startswith(DOC_MAC_PREFIX)


def person_accounts(passwd: str) -> list[str]:
    """Contas de pessoas: UID de 1000 a 59999 que não sejam previstas pela norma."""
    names = []
    for line in passwd.splitlines():
        parts = line.split(":")
        if len(parts) < 3 or not parts[2].isdigit():
            continue
        name, uid = parts[0], int(parts[2])
        if 1000 <= uid < 60000 and name not in KEEP_ACCOUNTS:
            names.append(name)
    return names


@dataclass
class Anonymizer:
    """Guarda os substitutos já usados, para que o mesmo valor vire sempre o mesmo texto."""

    hostname: str | None = None
    accounts: list[str] = field(default_factory=list)
    _ipv4: dict[str, str] = field(default_factory=dict)
    _ipv6: dict[str, str] = field(default_factory=dict)
    _mac: dict[str, str] = field(default_factory=dict)
    _people: dict[str, str] = field(default_factory=dict)

    def __post_init__(self) -> None:
        admins = 0
        others = 0
        for name in self.accounts:
            if name.startswith("admin-"):
                admins += 1
                self._people[name] = f"admin-person-{admins}"
            else:
                others += 1
                self._people[name] = f"person-{others}"
        # Nomes mais longos primeiro, para `admin-maria-souza` não virar `admin-person-1-souza`.
        ordered = sorted(self._people, key=len, reverse=True)
        self._people_re = (
            re.compile(r"(?<![\w.-])(" + "|".join(map(re.escape, ordered)) + r")(?![\w-])")
            if ordered
            else None
        )
        self._host_re = (
            re.compile(r"(?<![\w-])" + re.escape(self.hostname) + r"(?![\w-])")
            if self.hostname
            else None
        )

    def _public_ipv4(self, match: re.Match[str]) -> str:
        text = match.group(1)
        if not is_public_ip(text):
            return text
        if text not in self._ipv4:
            index = len(self._ipv4)
            block, offset = DOC_IPV4_BLOCKS[min(index // 254, 2)], index % 254 + 1
            self._ipv4[text] = f"{block}{offset}"
        return self._ipv4[text]

    def _public_ipv6(self, match: re.Match[str]) -> str:
        text = match.group(1)
        if not is_public_ip(text):
            return text
        key = str(ipaddress.ip_address(text))
        if key not in self._ipv6:
            self._ipv6[key] = f"2001:db8::{len(self._ipv6) + 1:x}"
        return self._ipv6[key]

    def _mac_address(self, match: re.Match[str]) -> str:
        text = match.group(1).lower()
        if is_documentation_mac(text):
            return match.group(1)
        if text not in self._mac:
            self._mac[text] = f"{DOC_MAC_PREFIX}{len(self._mac) + 1:02x}"
        return self._mac[text]

    def text(self, value: str) -> str:
        value = SSH_KEY.sub(r"\1 <chave>", value)
        value = WG_KEY.sub("<chave>", value)
        value = MAC.sub(self._mac_address, value)
        value = IPV6.sub(self._public_ipv6, value)
        value = IPV4.sub(self._public_ipv4, value)
        if self._host_re is not None:
            value = self._host_re.sub(HOST_PLACEHOLDER, value)
        if self._people_re is not None:
            value = self._people_re.sub(lambda m: self._people[m.group(1)], value)
        return value

    def document(self, value: Any) -> Any:
        """Anonimiza todos os textos de uma estrutura JSON (chaves dos dicionários inclusive)."""
        if isinstance(value, str):
            return self.text(value)
        if isinstance(value, list):
            return [self.document(item) for item in value]
        if isinstance(value, dict):
            return {self.text(k): self.document(v) for k, v in value.items()}
        return value


def find_leaks(value: Any) -> list[str]:
    """O que ainda parece sensível num documento: IP público, MAC real ou chave."""
    leaks: list[str] = []
    if isinstance(value, str):
        leaks += [f"IP público {m}" for m in IPV4.findall(value) if is_public_ip(m)]
        leaks += [f"IP público {m}" for m in IPV6.findall(value) if is_public_ip(m)]
        leaks += [f"MAC {m}" for m in MAC.findall(value) if not is_documentation_mac(m)]
        leaks += [f"chave {m[:8]}..." for m in WG_KEY.findall(value)]
        leaks += [f"chave SSH {m}" for m in SSH_KEY.findall(value)]
    elif isinstance(value, list):
        for item in value:
            leaks += find_leaks(item)
    elif isinstance(value, dict):
        for key, item in value.items():
            leaks += find_leaks(key) + find_leaks(item)
    return leaks
