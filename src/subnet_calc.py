"""IPv4 subnet calculations and host-capacity prefix selection."""

import ipaddress

from validators import (
    IPV4_TOTAL_BITS,
    MAX_PREFIX,
    MIN_PREFIX,
    _validate_host_count,
    _validate_ipv4_integer,
    _validate_prefix,
)

RESERVED_ADDRESSES = 2
HOST_TOO_LARGE = "Number of hosts is too large"

def prefix_to_mask(prefix: int) -> int:
    """Convert a supported CIDR prefix to a 32-bit subnet-mask integer."""
    _validate_prefix(prefix)
    network = ipaddress.IPv4Network((0, prefix))
    return int(network.netmask)

def calculate_subnet(address: int, prefix: int) -> dict:
    """Return network, mask, broadcast, usable range, and address counts.

    Args:
        address: IPv4 address represented as a 32-bit integer.
        prefix: Supported CIDR prefix from /1 through /30.

    Returns:
        The shared subnet-result dictionary defined in the project design.
    """
    _validate_ipv4_integer(address)
    _validate_prefix(prefix)

    network = ipaddress.IPv4Network((address, prefix), strict=False)
    first_host = network.network_address + 1
    last_host = network.broadcast_address - 1

    return {
        "network": str(network.network_address),
        "prefix": prefix,
        "subnet_mask": str(network.netmask),
        "broadcast": str(network.broadcast_address),
        "first_usable_host": str(first_host),
        "last_usable_host": str(last_host),
        "total_addresses": network.num_addresses,
        "usable_hosts": network.num_addresses - RESERVED_ADDRESSES,
    }

def find_prefix_for_hosts(hosts: int) -> int:
    """Return the smallest supported subnet prefix for the requested hosts."""
    _validate_host_count(hosts)

    for prefix in range(MAX_PREFIX, MIN_PREFIX - 1, -1):
        total_addresses = 1 << (IPV4_TOTAL_BITS - prefix)
        usable_hosts = total_addresses - RESERVED_ADDRESSES
        if usable_hosts >= hosts:
            return prefix

    raise ValueError(HOST_TOO_LARGE)
