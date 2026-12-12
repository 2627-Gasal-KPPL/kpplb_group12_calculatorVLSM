"""VLSMCLI: an IPv4 subnetting and VLSM allocation toolkit."""

import ipaddress
from collections.abc import Iterable

from rich import box
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich.tree import Tree


# -----------------------------------------------------------------------------
# Constants and console setup
# -----------------------------------------------------------------------------

IPV4_TOTAL_BITS = 32
IPV4_ADDRESS_LIMIT = 1 << IPV4_TOTAL_BITS
IPV4_OCTET_BITS = 8
RESERVED_ADDRESSES = 2
MIN_PREFIX = 1
MAX_PREFIX = 30

EMPTY_INPUT = "Input cannot be empty"
INVALID_IPV4_ADDRESS = "Invalid IPv4 address"
INVALID_PREFIX = "Invalid prefix. Enter a number from 1 to 30"
INVALID_SUBNET_FORMAT = "Invalid subnet. Use the format 192.168.1.0/24"
PLEASE_ENTER_NUMBER = "Please enter a number"
HOSTS_AT_LEAST_ONE = "Number of hosts must be at least 1"
HOST_REQUIREMENTS_POSITIVE = "Host requirements must be positive numbers"
HOST_TOO_LARGE = "Number of hosts is too large"
NOT_ENOUGH_SPACE = "Not enough address space in the parent network"
INVALID_MENU_OPTION = "Invalid menu option. Please select 0 to 4"

ALLOCATION_SYMBOLS = ("█", "▓", "▒", "░")
ALLOCATION_STYLES = ("cyan", "magenta", "blue", "green", "yellow", "bright_cyan")
BAR_WIDTH_PADDING = 8
SECTION_SPACING_LINES = 1
MAIN_MENU_SPACING_LINES = 2

console = Console()


# -----------------------------------------------------------------------------
# Input validation and parsing
# -----------------------------------------------------------------------------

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


# -----------------------------------------------------------------------------
# Subnet and host-requirement calculations
# -----------------------------------------------------------------------------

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


# -----------------------------------------------------------------------------
# VLSM allocation and IP membership
# -----------------------------------------------------------------------------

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


def ip_in_subnet(address: int, network: int, prefix: int) -> bool:
    """Return whether an IPv4 address belongs to a subnet, including its boundaries."""
    _validate_ipv4_integer(address)
    _validate_ipv4_integer(network)
    mask = prefix_to_mask(prefix)
    return (address & mask) == (network & mask)


# -----------------------------------------------------------------------------
# Terminal presentation functions
# -----------------------------------------------------------------------------

def show_banner() -> None:
    """Display the VLSMCLI welcome banner."""
    wordmark = (
        "█   █  █       ████  █   █   ████  █      █████\n"
        "█   █  █      █      ██ ██  █      █        █\n"
        "█   █  █      █      █ █ █  █      █        █\n"
        "█   █  █       ███   █   █  █      █        █\n"
        " █ █   █          █  █   █  █      █        █\n"
        " █ █   █          █  █   █  █      █        █\n"
        "  █    █████  ████   █   █   ████  █████  █████"
    )
    content = Text(wordmark, style="bold cyan", justify="center")
    content.append("\n\nIPv4 SUBNETTING TOOLKIT", style="bold white")
    content.append("\nCalculate. Allocate. Understand.", style="dim")
    console.print(Panel(content, border_style="cyan", padding=(1, 2)))


def display_menu() -> None:
    """Display the four application features and the exit option."""
    menu = Table(title="MAIN MENU", box=box.ROUNDED, show_lines=True)
    menu.add_column("Option", justify="center", style="bold cyan")
    menu.add_column("Feature", style="bold")
    menu.add_column("Description")
    menu.add_row("1", "Subnet Calculator", "Calculate IPv4 subnet information")
    menu.add_row("2", "Host Requirement", "Find the smallest subnet that fits")
    menu.add_row("3", "VLSM Allocator", "Allocate non-overlapping subnet blocks")
    menu.add_row(
        "4", "IP Membership Checker", "Check whether an IP belongs to a subnet"
    )
    menu.add_row("0", "Exit", "Close the application")
    console.print(menu)


def show_error(message: str) -> None:
    """Display an expected input or calculation error in plain language."""
    error_panel = Panel(
        Text(message, style="red"), title="Error", border_style="red"
    )
    console.print(error_panel)


def show_success(message: str) -> None:
    """Display a completed-action message without relying on color alone."""
    console.print(f"✓ {message}", style="green")


def add_section_spacing(lines: int = SECTION_SPACING_LINES) -> None:
    """Add vertical whitespace between major terminal sections."""
    for _ in range(lines):
        console.print()


def prompt_input(prompt: str) -> str:
    """Display an input prompt after a clear visual separation."""
    add_section_spacing()
    return console.input(prompt)


def prompt_yes_no(question: str, default: bool = False) -> bool:
    """Ask a clearly explained yes/no question and validate the response."""
    default_label = "Yes" if default else "No"

    instructions = Text()
    instructions.append(f"{question}\n\n", style="bold")
    instructions.append("Type ")
    instructions.append("y", style="bold green")
    instructions.append(" or ")
    instructions.append("yes", style="bold green")
    instructions.append(" for Yes.\n")
    instructions.append("Type ")
    instructions.append("n", style="bold yellow")
    instructions.append(" or ")
    instructions.append("no", style="bold yellow")
    instructions.append(" for No.\n")
    instructions.append(
        f"Press Enter to choose {default_label}.",
        style="dim",
    )
    console.print(
        Panel(
            instructions,
            title="CHOOSE AN OPTION",
            border_style="cyan",
            padding=(1, 2),
        )
    )

    while True:
        answer = console.input("Your choice (y/n): ").strip().casefold()
        if not answer:
            return default
        if answer in {"y", "yes"}:
            return True
        if answer in {"n", "no"}:
            return False

        show_error("Please type 'y' or 'yes' for Yes, or 'n' or 'no' for No.")


def show_subnet_result(input_cidr: str, subnet: dict) -> None:
    """Display the result of the subnet calculator."""
    add_section_spacing()
    result = Table(title="SUBNET CALCULATION RESULT", box=box.ROUNDED)
    result.add_column("Field", style="cyan")
    result.add_column("Value", style="bold")
    result.add_row("Input Address", input_cidr)
    result.add_row("Network", f"{subnet['network']}/{subnet['prefix']}")
    result.add_row("Subnet Mask", subnet["subnet_mask"])
    result.add_row("Broadcast", subnet["broadcast"])
    result.add_row("First Host", subnet["first_usable_host"])
    result.add_row("Last Host", subnet["last_usable_host"])
    result.add_row("Total Addresses", f"{subnet['total_addresses']:,}")
    result.add_row("Usable Hosts", f"{subnet['usable_hosts']:,}")
    console.print(result)
    add_section_spacing()
    show_success("Subnet calculation completed.")


def show_host_requirement_result(required_hosts: int, prefix: int) -> None:
    """Display the smallest supported subnet for a host requirement."""
    add_section_spacing()
    subnet = calculate_subnet(0, prefix)
    result = Table(title="HOST REQUIREMENT RESULT", box=box.ROUNDED)
    result.add_column("Field", style="cyan")
    result.add_column("Value", style="bold")
    result.add_row("Required Hosts", f"{required_hosts:,}")
    result.add_row("CIDR Prefix", f"/{prefix}")
    result.add_row("Subnet Mask", subnet["subnet_mask"])
    result.add_row("Total Addresses", f"{subnet['total_addresses']:,}")
    result.add_row("Usable Hosts", f"{subnet['usable_hosts']:,}")
    console.print(result)
    add_section_spacing()
    show_success("Host requirement calculation completed.")


def _format_binary_address(address: int, prefix: int) -> Text:
    """Format 32 address bits, distinguishing network and host portions."""
    binary = Text()
    for bit_position in range(IPV4_TOTAL_BITS):
        if bit_position == prefix:
            binary.append(" | ", style="bold white")
        bit = (address >> (IPV4_TOTAL_BITS - bit_position - 1)) & 1
        style = "bold blue" if bit_position < prefix else "bold yellow"
        binary.append(str(bit), style=style)
        if bit_position % IPV4_OCTET_BITS == IPV4_OCTET_BITS - 1:
            if bit_position < IPV4_TOTAL_BITS - 1:
                binary.append(" ")
    return binary


def render_binary_breakdown(address: int, subnet: dict) -> None:
    """Display the optional binary explanation for an existing subnet result."""
    prefix = subnet["prefix"]
    mask = int(ipaddress.IPv4Address(subnet["subnet_mask"]))
    network = int(ipaddress.IPv4Address(subnet["network"]))

    breakdown = Table(box=box.SIMPLE, show_header=True)
    breakdown.add_column("Value", style="cyan")
    breakdown.add_column("Octet 1   Octet 2   Octet 3   Octet 4")
    breakdown.add_row("Address (A)", _format_binary_address(address, prefix))
    breakdown.add_row("Subnet Mask (M)", _format_binary_address(mask, prefix))
    breakdown.add_row("Network (N)", _format_binary_address(network, prefix))
    console.print("Blue = network bits    Yellow = host bits")
    console.print(Panel(breakdown, title="BINARY BREAKDOWN", border_style="cyan"))
    host_bits = IPV4_TOTAL_BITS - prefix
    console.print(
        f"Prefix: /{prefix}   Network bits: {prefix}   Host bits: {host_bits}"
    )


def _append_free_segment(
    segments: list[tuple[int, str, str]],
    start_address: int,
    end_address: int,
) -> None:
    """Append a free-address segment when the range is not empty."""
    if end_address > start_address:
        segments.append((end_address - start_address, "·", "dim"))


def _build_allocation_segments(
    parent_start: int, parent_end: int, allocations: list[dict]
) -> list[tuple[int, str, str]]:
    """Describe allocated and free address ranges in ascending address order."""
    ordered = sorted(
        allocations,
        key=lambda item: int(ipaddress.IPv4Address(item["network"])),
    )
    segments = []
    next_address = parent_start
    for index, allocation in enumerate(ordered):
        subnet_start = int(ipaddress.IPv4Address(allocation["network"]))
        subnet_end = subnet_start + allocation["total_addresses"]
        _append_free_segment(segments, next_address, subnet_start)
        symbol = ALLOCATION_SYMBOLS[index % len(ALLOCATION_SYMBOLS)]
        style = ALLOCATION_STYLES[index % len(ALLOCATION_STYLES)]
        segments.append((allocation["total_addresses"], symbol, style))
        next_address = subnet_end
    _append_free_segment(segments, next_address, parent_end)
    return segments


def _allocate_bar_cells(
    segments: list[tuple[int, str, str]],
    total_addresses: int,
    bar_width: int,
) -> list[int]:
    """Distribute terminal cells proportionally using the largest remainders."""
    numerators = [size * bar_width for size, _, _ in segments]
    cell_counts = [value // total_addresses for value in numerators]
    remaining_cells = bar_width - sum(cell_counts)
    remainders = [value % total_addresses for value in numerators]
    priority = sorted(
        range(len(segments)),
        key=lambda index: remainders[index],
        reverse=True,
    )

    for index in priority[:remaining_cells]:
        cell_counts[index] += 1
    return cell_counts


def _build_allocation_bar(
    segments: list[tuple[int, str, str]],
    cell_counts: list[int],
) -> Text:
    """Build the Rich text bar from proportional segment widths."""
    bar = Text()
    for (_, symbol, style), cell_count in zip(segments, cell_counts):
        bar.append(symbol * cell_count, style=style)
    return bar


def _render_allocation_summary(
    parent: ipaddress.IPv4Network,
    allocations: list[dict],
    free_addresses: int,
) -> None:
    """Display total allocated and free address counts."""
    allocated = parent.num_addresses - free_addresses
    percentage = allocated / parent.num_addresses * 100
    console.print(
        f"parent {parent}   subnets {len(allocations)}   "
        f"allocated {allocated:,} of {parent.num_addresses:,} "
        f"({percentage:.1f}%)   free {free_addresses:,}"
    )


def _render_allocation_legend(
    parent: ipaddress.IPv4Network, allocations: list[dict], free_addresses: int
) -> None:
    """Explain each allocation-bar segment and the remaining free space."""
    for index, allocation in enumerate(allocations):
        symbol = ALLOCATION_SYMBOLS[index % len(ALLOCATION_SYMBOLS)]
        style = ALLOCATION_STYLES[index % len(ALLOCATION_STYLES)]
        percentage = allocation["total_addresses"] / parent.num_addresses * 100
        console.print(
            f"{symbol} Subnet {index + 1} /{allocation['prefix']} — "
            f"{allocation['total_addresses']:,} addresses ({percentage:.2f}%)",
            style=style,
        )
    if free_addresses:
        percentage = free_addresses / parent.num_addresses * 100
        console.print(
            f"· Free — {free_addresses:,} addresses ({percentage:.2f}%)",
            style="dim",
        )


def render_allocation_bar(
    parent_address: int, parent_prefix: int, allocations: list[dict]
) -> None:
    """Render a proportional bar and legend for allocated and free addresses."""
    parent = ipaddress.IPv4Network((parent_address, parent_prefix), strict=False)
    parent_start = int(parent.network_address)
    parent_end = parent_start + parent.num_addresses
    segments = _build_allocation_segments(parent_start, parent_end, allocations)
    bar_width = max(1, console.width - BAR_WIDTH_PADDING)
    cell_counts = _allocate_bar_cells(segments, parent.num_addresses, bar_width)
    free_addresses = parent.num_addresses - sum(
        item["total_addresses"] for item in allocations
    )

    _render_allocation_summary(parent, allocations, free_addresses)
    allocation_bar = _build_allocation_bar(segments, cell_counts)
    console.print(Panel(allocation_bar, title="ALLOCATION", border_style="cyan"))
    _render_allocation_legend(parent, allocations, free_addresses)

def _find_allocations_in_block(
    block_start: int,
    block_end: int,
    allocations: list[dict],
) -> list[tuple[int, int, int, dict]]:
    """Return allocations fully contained by one CIDR block."""
    matching = []
    for index, allocation in enumerate(allocations):
        start = int(ipaddress.IPv4Address(allocation["network"]))
        end = start + allocation["total_addresses"]
        if block_start <= start and end <= block_end:
            matching.append((index, start, end, allocation))
    return matching


def _find_exact_allocation(
    matching: list[tuple[int, int, int, dict]],
    block_start: int,
    block_end: int,
) -> tuple[int, int, int, dict] | None:
    """Find an allocation that exactly occupies the current CIDR block."""
    return next(
        (item for item in matching if item[1] == block_start and item[2] == block_end),
        None,
    )


def _find_root_allocation(
    parent_start: int,
    parent_end: int,
    allocations: list[dict],
) -> int | None:
    """Return the index of an allocation that exactly matches the parent network."""
    for index, allocation in enumerate(allocations):
        start = int(ipaddress.IPv4Address(allocation["network"]))
        allocation_end = start + allocation["total_addresses"]
        if start == parent_start and allocation_end == parent_end:
            return index
    return None


class AllocationTreeBuilder:
    """Build the static CIDR split tree from completed allocation records."""

    def __init__(self, allocations: list[dict]) -> None:
        self.allocations = allocations

    def build(self, parent: ipaddress.IPv4Network) -> Tree:
        """Create a tree rooted at the parent network."""
        parent_start = int(parent.network_address)
        parent_end = parent_start + parent.num_addresses
        root_index = _find_root_allocation(parent_start, parent_end, self.allocations)
        if root_index is not None:
            return Tree(f"{parent}  Subnet {root_index + 1}  Allocated")

        tree = Tree(f"{parent}  Parent")
        child_prefix = parent.prefixlen + 1
        child_size = 1 << (IPV4_TOTAL_BITS - child_prefix)
        self.add_branch(tree, parent_start, child_prefix)
        self.add_branch(tree, parent_start + child_size, child_prefix)
        return tree

    def add_branch(self, node: Tree, block_start: int, block_prefix: int) -> None:
        """Add an allocated or free block, splitting only when necessary."""
        block_size = 1 << (IPV4_TOTAL_BITS - block_prefix)
        block_end = block_start + block_size
        matching = _find_allocations_in_block(block_start, block_end, self.allocations)
        exact = _find_exact_allocation(matching, block_start, block_end)
        block = ipaddress.IPv4Network((block_start, block_prefix))
        if exact:
            node.add(f"{block}  Subnet {exact[0] + 1}  Allocated")
            return
        if not matching:
            node.add(f"{block}  Free")
            return

        branch = node.add(str(block))
        child_prefix = block_prefix + 1
        child_size = 1 << (IPV4_TOTAL_BITS - child_prefix)
        self.add_branch(branch, block_start, child_prefix)
        self.add_branch(branch, block_start + child_size, child_prefix)


def render_allocation_tree(
    parent_address: int, parent_prefix: int, allocations: list[dict]
) -> None:
    """Render the parent network's CIDR splits, allocated subnets, and free blocks."""
    parent = ipaddress.IPv4Network((parent_address, parent_prefix), strict=False)
    tree = AllocationTreeBuilder(allocations).build(parent)
    console.print(Panel(tree, title="VLSM SPLIT TREE", border_style="cyan"))


def _show_parent_normalization(
    parent_address: int,
    parent_prefix: int,
    parent: ipaddress.IPv4Network,
) -> bool:
    """Explain whether a supplied parent address contains host bits."""
    if int(parent.network_address) == parent_address:
        return False

    original = f"{ipaddress.IPv4Address(parent_address)}/{parent_prefix}"
    console.print(
        f"Parent network normalized: {original} → {parent}", style="yellow"
    )
    return True


def _build_vlsm_table(allocations: list[dict]) -> Table:
    """Build the exact allocation table from the shared subnet records."""
    result = Table(title="VLSM ALLOCATION RESULT", box=box.ROUNDED)
    result.add_column("Required", justify="right")
    result.add_column("Subnet", style="cyan")
    result.add_column("Mask")
    result.add_column("Usable Range")
    result.add_column("Broadcast")
    for allocation in allocations:
        subnet = f"{allocation['network']}/{allocation['prefix']}"
        usable_range = (
            f"{allocation['first_usable_host']} - "
            f"{allocation['last_usable_host']}"
        )
        result.add_row(
            f"{allocation['required_hosts']:,}", subnet,
            allocation["subnet_mask"], usable_range, allocation["broadcast"],
        )
    return result


def show_vlsm_result(
    parent_address: int,
    parent_prefix: int,
    allocations: list[dict],
) -> None:
    """Display the allocation table and both R3 visual summaries."""
    parent = ipaddress.IPv4Network((parent_address, parent_prefix), strict=False)
    add_section_spacing()
    was_normalized = _show_parent_normalization(
        parent_address, parent_prefix, parent
    )
    if was_normalized:
        add_section_spacing()
    console.print(_build_vlsm_table(allocations))
    add_section_spacing()
    render_allocation_bar(parent_address, parent_prefix, allocations)
    add_section_spacing()
    render_allocation_tree(parent_address, parent_prefix, allocations)
    add_section_spacing()
    show_success("VLSM allocation completed.")


def show_ip_membership_result(address: int, subnet: dict, belongs: bool) -> None:
    """Display whether an IPv4 address belongs to the specified subnet."""
    add_section_spacing()
    status = (
        "✓ IP belongs to this subnet."
        if belongs
        else "✖ IP does not belong to this subnet."
    )
    result = Table(title="IP MEMBERSHIP RESULT", box=box.ROUNDED)
    result.add_column("Field", style="cyan")
    result.add_column("Value", style="bold")
    result.add_row("IP Address", str(ipaddress.IPv4Address(address)))
    result.add_row("Subnet", f"{subnet['network']}/{subnet['prefix']}")
    status_style = "green" if belongs else "red"
    result.add_row("Result", Text(status, style=status_style))
    console.print(result)
    add_section_spacing()
    show_success("IP membership check completed.")


# -----------------------------------------------------------------------------
# Feature workflows and application entry point
# -----------------------------------------------------------------------------

def _run_subnet_calculator() -> None:
    """Collect input and run requirement R1."""
    input_cidr = prompt_input("IPv4 address/CIDR (example: 192.168.1.10/26): ")
    address, prefix = parse_cidr(input_cidr)
    subnet = calculate_subnet(address, prefix)
    show_subnet_result(input_cidr.strip(), subnet)

    add_section_spacing()
    if prompt_yes_no("Show binary breakdown?", default=False):
        add_section_spacing()
        render_binary_breakdown(address, subnet)


def _run_host_requirement_calculator() -> None:
    """Collect input and run requirement R2."""
    value = prompt_input("Required usable hosts (example: 50): ")
    required_hosts = parse_positive_int(value)
    prefix = find_prefix_for_hosts(required_hosts)
    show_host_requirement_result(required_hosts, prefix)


def _run_vlsm_allocator() -> None:
    """Collect input and run requirement R3."""
    parent_input = prompt_input("Parent network (example: 192.168.10.0/24): ")
    parent_address, parent_prefix = parse_cidr(parent_input)
    host_input = prompt_input(
        "Host requirements, comma-separated (example: 100, 50, 20, 10): "
    )
    requirements = parse_hosts_list(host_input)
    allocations = allocate_vlsm(parent_address, parent_prefix, requirements)
    show_vlsm_result(parent_address, parent_prefix, allocations)


def _run_ip_membership_checker() -> None:
    """Collect input and run requirement R4."""
    address_input = prompt_input("IPv4 address (example: 192.168.1.40): ")
    address = parse_ipv4_address(address_input)
    subnet_input = prompt_input("Subnet (example: 192.168.1.0/26): ")
    network, prefix = parse_cidr(subnet_input)
    belongs = ip_in_subnet(address, network, prefix)
    subnet = calculate_subnet(network, prefix)
    show_ip_membership_result(address, subnet, belongs)


MENU_ACTIONS = {
    "1": _run_subnet_calculator,
    "2": _run_host_requirement_calculator,
    "3": _run_vlsm_allocator,
    "4": _run_ip_membership_checker,
}


def main() -> None:
    """Run the VLSMCLI menu until the user chooses to exit."""
    show_banner()
    while True:
        add_section_spacing(MAIN_MENU_SPACING_LINES)
        display_menu()
        choice = prompt_input("Select an option [0-4]: ").strip()
        if choice == "0":
            console.print("Goodbye!", style="bold cyan")
            return

        action = MENU_ACTIONS.get(choice)
        if action is None:
            show_error(INVALID_MENU_OPTION)
            continue

        try:
            action()
        except ValueError as error:
            show_error(str(error))


if __name__ == "__main__":
    main()
