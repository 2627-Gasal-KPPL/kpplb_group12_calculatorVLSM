"""VLSM allocation and IP membership check (R3, R4).

Owner: Matthew

Addresses are 32-bit integers inside this module. The functions below are
imported from Irsyad's module `subnet_calc.py` and are expected to work like this:

    prefix_to_mask(prefix)          -> mask as an integer
    calculate_subnet(address, prefix) -> subnet dictionary (see docs/04_design.md),
                                        where `address` is an integer
    find_prefix_for_hosts(hosts)    -> smallest prefix with enough usable hosts,
                                        raises ValueError if hosts is too large
"""

from subnet_calc import calculate_subnet, find_prefix_for_hosts, prefix_to_mask

NOT_ENOUGH_SPACE = "Not enough address space in the parent network"
EMPTY_INPUT = "Input cannot be empty"


def allocate_vlsm(parent_address, parent_prefix, requirements):
    """Allocate non-overlapping subnets inside a parent network (R3).

    parent_address: parent IP address as an integer. If it has host bits set,
                    its network address is used.
    parent_prefix:  prefix length of the parent network.
    requirements:   list of host requirements (positive integers).

    Returns a list of subnet dictionaries in allocation order (largest
    requirement first). Each dictionary has the key "required" plus the keys
    returned by calculate_subnet().

    Raises ValueError with a user-facing message when the list is empty or
    the requirements do not fit in the parent network. No partial result is
    returned.
    """
    if not requirements:
        raise ValueError(EMPTY_INPUT)

    parent_network = parent_address & prefix_to_mask(parent_prefix)
    parent_end = parent_network + 2 ** (32 - parent_prefix)

    next_free = parent_network
    allocations = []

    # sorted() with reverse=True keeps equal requirements in the order typed.
    for required in sorted(requirements, reverse=True):
        try:
            prefix = find_prefix_for_hosts(required)
        except ValueError:
            # A requirement no subnet can hold cannot fit in the parent either.
            raise ValueError(NOT_ENOUGH_SPACE) from None

        size = 2 ** (32 - prefix)
        if next_free + size > parent_end:
            raise ValueError(NOT_ENOUGH_SPACE)

        subnet = calculate_subnet(next_free, prefix)
        allocations.append({"required": required, **subnet})
        next_free += size

    return allocations


def ip_in_subnet(address, network, prefix):
    """Return True if the IP address belongs to the subnet (R4).

    address: IP address as an integer.
    network: network address of the subnet as an integer.
    prefix:  prefix length of the subnet.
    """
    mask = prefix_to_mask(prefix)
    return (address & mask) == (network & mask)