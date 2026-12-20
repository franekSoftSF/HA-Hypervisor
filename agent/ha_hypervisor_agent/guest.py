"""What runs inside a VM: its operating system and its addresses, the same way for every platform."""

from __future__ import annotations

from collections.abc import Iterable
from ipaddress import ip_address

OS_WINDOWS = "windows"
OS_LINUX = "linux"
OS_OTHER = "other"

_LINUX_NAMES = (
    "linux", "ubuntu", "debian", "centos", "red hat", "rhel", "fedora", "suse", "rocky",
    "alpine", "photon", "coreos", "gentoo", "nixos", "proxmox", "raspbian", "mint",
)  # fmt: skip

# Proxmox "ostype" of a QEMU VM: the setting chosen in the VM wizard.
_QEMU_OS = {
    "l24": "Linux 2.4",
    "l26": "Linux",
    "solaris": "Solaris",
    "wxp": "Windows XP/2003",
    "w2k": "Windows 2000",
    "w2k3": "Windows 2003",
    "w2k8": "Windows Vista/2008",
    "wvista": "Windows Vista/2008",
    "win7": "Windows 7/2008 R2",
    "win8": "Windows 8/2012",
    "win10": "Windows 10/2016/2019",
    "win11": "Windows 11/2022/2025",
}

# Interfaces containers and VPN plugins create inside a guest: not its own addresses.
_VIRTUAL_INTERFACES = ("docker", "br-", "veth", "virbr", "cni", "flannel", "cali", "podman")


def os_family(*names: str | None) -> str | None:
    """Return windows, linux or other from the first name that tells, None when none is known."""
    known = [name.lower() for name in names if name]
    for name in known:
        if "windows" in name:
            return OS_WINDOWS
        if any(word in name for word in _LINUX_NAMES):
            return OS_LINUX
    return OS_OTHER if known else None


def qemu_os_name(ostype: str | None) -> str | None:
    """Return the name of a Proxmox QEMU ostype, None when it says nothing ("other")."""
    return _QEMU_OS.get(ostype or "")


def is_virtual_interface(name: str | None) -> bool:
    """Return True for interfaces that belong to containers inside the guest."""
    return (name or "").lower().startswith(_VIRTUAL_INTERFACES)


def clean_addresses(addresses: Iterable[str | None]) -> list[str]:
    """Return usable addresses once each, IPv4 first, without loopback and link-local ones."""
    found: dict[str, int] = {}
    for text in addresses:
        try:
            address = ip_address(str(text or "").split("/")[0].split("%")[0])
        except ValueError:
            continue
        if not (address.is_loopback or address.is_link_local or address.is_unspecified or address.is_multicast):
            found.setdefault(str(address), address.version)
    return sorted(found, key=found.__getitem__)
