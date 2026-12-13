"""VLSM subnet allocation logic."""

import ipaddress
from collections.abc import Iterable

from subnet_calc import IPV4_TOTAL_BITS, calculate_subnet, find_prefix_for_hosts
from validators import (
    EMPTY_INPUT,
    HOST_REQUIREMENTS_POSITIVE,
    _validate_ipv4_integer,
    _validate_prefix,
)

NOT_ENOUGH_SPACE = "Not enough address space in the parent network"

def _align_address(address: int, block_size: int) -> int:
    """Move an address forward to the next valid subnet-block boundary."""
    return ((address + block_size - 1) // block_size) * block_size

def _prepare_host_requirements(requirements: Iterable[int]) -> list[int]:
    """Materialize and validate the requested host counts."""
    if requirements is None:
        raise ValueError(EMPTY_INPUT)
    try:
        host_requirements = list(requirements)
    except TypeError:
        raise ValueError(HOST_REQUIREMENTS_POSITIVE) from None
    if not host_requirements:
        raise ValueError(EMPTY_INPUT)
    for required_hosts in host_requirements:
        if (
            isinstance(required_hosts, bool)
            or not isinstance(required_hosts, int)
            or required_hosts <= 0
        ):
            raise ValueError(HOST_REQUIREMENTS_POSITIVE)
    return host_requirements

def _allocate_required_subnet(
    next_address: int,
    parent_end: int,
    required_hosts: int,
) -> tuple[dict, int]:
    """Allocate one aligned subnet and return its record and next free address."""
    prefix = find_prefix_for_hosts(required_hosts)
    block_size = 1 << (IPV4_TOTAL_BITS - prefix)
    # Each subnet must start on a boundary matching its block size.
    subnet_start = _align_address(next_address, block_size)
    subnet_end = subnet_start + block_size
    if subnet_end > parent_end:
        raise ValueError(NOT_ENOUGH_SPACE)
    subnet = calculate_subnet(subnet_start, prefix)
    return {"required_hosts": required_hosts, **subnet}, subnet_end

def allocate_vlsm(
    parent_address: int, parent_prefix: int, requirements: Iterable[int]
) -> list[dict]:
    """Allocate non-overlapping subnets from largest host requirement to smallest.

    Args:
        parent_address: Parent IPv4 address represented as a 32-bit integer.
        parent_prefix: Supported CIDR prefix for the parent network.
        requirements: Positive usable-host counts, kept stable when equal.

    Returns:
        Allocation records containing ``required_hosts`` and subnet fields.

    Raises:
        ValueError: If requirements are invalid, too large, or do not fit.
    """
    _validate_ipv4_integer(parent_address)
    _validate_prefix(parent_prefix)
    host_requirements = _prepare_host_requirements(requirements)
    parent = ipaddress.IPv4Network((parent_address, parent_prefix), strict=False)
    parent_start = int(parent.network_address)
    parent_end = parent_start + parent.num_addresses
    next_free = parent_start
    allocations = []

    # Larger blocks are placed first; stable sorting preserves equal-size input order.
    for required_hosts in sorted(host_requirements, reverse=True):
        allocation, next_free = _allocate_required_subnet(
            next_free, parent_end, required_hosts
        )
        allocations.append(allocation)
    return allocations
