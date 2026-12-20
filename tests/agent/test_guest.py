"""The operating system and the addresses of a guest, on both platforms."""

from __future__ import annotations

from types import SimpleNamespace

import pytest

from ha_hypervisor_agent.guest import clean_addresses, os_family
from ha_hypervisor_agent.vim import _nic_addresses


@pytest.mark.parametrize(
    ("names", "family"),
    [
        (("Microsoft Windows Server 2022 (64-bit)",), "windows"),
        (("Debian GNU/Linux 12 (64-bit)",), "linux"),
        (("Other 5.x or later Linux (64-bit)",), "linux"),
        (("Red Hat Enterprise Linux 9",), "linux"),
        (("FreeBSD 14",), "other"),
        # What the tools report decides, the wizard setting only helps.
        (("Ubuntu 24.04", "Microsoft Windows 10"), "linux"),
        (("Custom build", "Linux"), "linux"),
        ((None, ""), None),
    ],
)
def test_os_family(names, family):
    assert os_family(*names) == family


def test_addresses_are_cleaned():
    assert clean_addresses(
        ["fe80::1%eth0", "2001:db8::5", "127.0.0.1", "169.254.3.4", "10.0.0.5/24", None, "junk", "10.0.0.5", "10.0.0.6"]
    ) == ["10.0.0.5", "10.0.0.6", "2001:db8::5"]


def test_vmware_skips_cards_made_inside_the_guest():
    nics = [
        SimpleNamespace(deviceConfigId=4000, ipAddress=["10.0.0.5", "fe80::1"]),
        SimpleNamespace(deviceConfigId=-1, ipAddress=["172.17.0.1"]),
        SimpleNamespace(deviceConfigId=4001, ipAddress=None),
    ]
    assert _nic_addresses(nics) == ["10.0.0.5", "fe80::1"]
    assert _nic_addresses(None) == []


