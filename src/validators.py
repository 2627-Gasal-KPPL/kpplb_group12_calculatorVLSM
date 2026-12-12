"""Input validation and parsing for VLSMCLI."""

import ipaddress

IPV4_TOTAL_BITS = 32
IPV4_ADDRESS_LIMIT = 1 << IPV4_TOTAL_BITS
IPV4_OCTET_BITS = 8
MIN_PREFIX = 1
MAX_PREFIX = 30

EMPTY_INPUT = "Input cannot be empty"
INVALID_IPV4_ADDRESS = "Invalid IPv4 address"
INVALID_PREFIX = "Invalid prefix. Enter a number from 1 to 30"
INVALID_SUBNET_FORMAT = "Invalid subnet. Use the format 192.168.1.0/24"
PLEASE_ENTER_NUMBER = "Please enter a number"
HOSTS_AT_LEAST_ONE = "Number of hosts must be at least 1"
HOST_REQUIREMENTS_POSITIVE = "Host requirements must be positive numbers"

def _validate_ipv4_integer(address: int) -> None:
    """Raise ValueError unless address is a valid 32-bit IPv4 integer."""
    if isinstance(address, bool) or not isinstance(address, int):
        raise ValueError(INVALID_IPV4_ADDRESS)
    if not 0 <= address < IPV4_ADDRESS_LIMIT:
        raise ValueError(INVALID_IPV4_ADDRESS)

def _validate_prefix(prefix: int) -> None:
    """Raise ValueError unless prefix is within the supported CIDR range."""
    if isinstance(prefix, bool) or not isinstance(prefix, int):
        raise ValueError(INVALID_PREFIX)
    if not MIN_PREFIX <= prefix <= MAX_PREFIX:
        raise ValueError(INVALID_PREFIX)

def _validate_host_count(hosts: int) -> None:
    """Raise ValueError unless hosts is a positive integer."""
    if isinstance(hosts, bool) or not isinstance(hosts, int) or hosts <= 0:
        raise ValueError(HOSTS_AT_LEAST_ONE)

def parse_ipv4_address(value: str) -> int:
    """Parse a dotted-decimal IPv4 address and return its integer value."""
    if not value or not value.strip():
        raise ValueError(EMPTY_INPUT)
    try:
        return int(ipaddress.IPv4Address(value.strip()))
    except ipaddress.AddressValueError:
        raise ValueError(INVALID_IPV4_ADDRESS) from None

def parse_cidr(value: str) -> tuple[int, int]:
    """Parse an IPv4 CIDR string and return (address_integer, prefix)."""
    if not value or not value.strip():
        raise ValueError(EMPTY_INPUT)

    parts = value.strip().split("/")
    if len(parts) != 2 or not parts[0].strip() or not parts[1].strip():
        raise ValueError(INVALID_SUBNET_FORMAT)

    address = parse_ipv4_address(parts[0])
    try:
        prefix = int(parts[1])
    except ValueError:
        raise ValueError(INVALID_PREFIX) from None

    _validate_prefix(prefix)
    return address, prefix

def parse_positive_int(value: str) -> int:
    """Parse a positive whole number from terminal input."""
    if not value or not value.strip():
        raise ValueError(EMPTY_INPUT)
    try:
        number = int(value.strip())
    except ValueError:
        raise ValueError(PLEASE_ENTER_NUMBER) from None
    _validate_host_count(number)
    return number

def parse_hosts_list(value: str) -> list[int]:
    """Parse comma-separated positive host requirements in their input order."""
    if not value or not value.strip():
        raise ValueError(EMPTY_INPUT)

    items = [item.strip() for item in value.split(",")]
    if any(not item for item in items):
        raise ValueError(HOST_REQUIREMENTS_POSITIVE)

    try:
        return [parse_positive_int(item) for item in items]
    except ValueError:
        raise ValueError(HOST_REQUIREMENTS_POSITIVE) from None
