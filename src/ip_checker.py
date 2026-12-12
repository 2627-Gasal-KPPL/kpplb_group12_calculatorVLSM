"""IPv4 subnet membership checks."""

from subnet_calc import prefix_to_mask
from validators import _validate_ipv4_integer

def ip_in_subnet(address: int, network: int, prefix: int) -> bool:
    """Return whether an IPv4 address belongs to a subnet, including its boundaries."""
    _validate_ipv4_integer(address)
    _validate_ipv4_integer(network)
    mask = prefix_to_mask(prefix)
    return (address & mask) == (network & mask)
