"""Application workflows and command-line entry point for VLSMCLI."""

import ui
from ip_checker import ip_in_subnet
from subnet_calc import calculate_subnet, find_prefix_for_hosts
from validators import (
    parse_cidr,
    parse_hosts_list,
    parse_ipv4_address,
    parse_positive_int,
)
from vlsm import allocate_vlsm

INVALID_MENU_OPTION = "Invalid menu option. Please select 0 to 4"


def _run_subnet_calculator() -> None:
    """Collect input and run requirement R1."""
    input_cidr = ui.prompt_input("IPv4 address/CIDR (example: 192.168.1.10/26): ")
    address, prefix = parse_cidr(input_cidr)
    subnet = calculate_subnet(address, prefix)
    ui.show_subnet_result(input_cidr.strip(), subnet)

    ui.add_section_spacing()
    if ui.prompt_yes_no("Show binary breakdown?", default=False):
        ui.add_section_spacing()
        ui.render_binary_breakdown(address, subnet)


def _run_host_requirement_calculator() -> None:
    """Collect input and run requirement R2."""
    value = ui.prompt_input("Required usable hosts (example: 50): ")
    required_hosts = parse_positive_int(value)
    prefix = find_prefix_for_hosts(required_hosts)
    ui.show_host_requirement_result(required_hosts, prefix)


def _run_vlsm_allocator() -> None:
    """Collect input and run requirement R3."""
    parent_input = ui.prompt_input("Parent network (example: 192.168.10.0/24): ")
    parent_address, parent_prefix = parse_cidr(parent_input)
    host_input = ui.prompt_input(
        "Host requirements, comma-separated (example: 100, 50, 20, 10): "
    )
    requirements = parse_hosts_list(host_input)
    allocations = allocate_vlsm(parent_address, parent_prefix, requirements)
    ui.show_vlsm_result(parent_address, parent_prefix, allocations)


def _run_ip_membership_checker() -> None:
    """Collect input and run requirement R4."""
    address_input = ui.prompt_input("IPv4 address (example: 192.168.1.40): ")
    address = parse_ipv4_address(address_input)
    subnet_input = ui.prompt_input("Subnet (example: 192.168.1.0/26): ")
    network, prefix = parse_cidr(subnet_input)
    belongs = ip_in_subnet(address, network, prefix)
    subnet = calculate_subnet(network, prefix)
    ui.show_ip_membership_result(address, subnet, belongs)


MENU_ACTIONS = {
    "1": _run_subnet_calculator,
    "2": _run_host_requirement_calculator,
    "3": _run_vlsm_allocator,
    "4": _run_ip_membership_checker,
}


def main() -> None:
    """Run the VLSMCLI menu until the user chooses to exit."""
    ui.show_banner()
    while True:
        ui.add_section_spacing(ui.MAIN_MENU_SPACING_LINES)
        ui.display_menu()
        choice = ui.prompt_input("Select an option [0-4]: ").strip()
        if choice == "0":
            ui.console.print("Goodbye!", style="bold cyan")
            return

        action = MENU_ACTIONS.get(choice)
        if action is None:
            ui.show_error(INVALID_MENU_OPTION)
            continue

        try:
            action()
        except ValueError as error:
            ui.show_error(str(error))


if __name__ == "__main__":
    main()
