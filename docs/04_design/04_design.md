# Design: VLSMCLI

## VLSM and IP Membership Checker

<!-- Matthew's sections. Irsyad adds the main menu, Subnet Calculator, and Host Requirement Calculator sections to this file. -->

## Commands

| Menu | What it does | Use case | Req |
|------|--------------|----------|-----|
| `3` | Allocate VLSM subnets inside a parent network | UC3 | R3 |
| `4` | Check whether an IP address belongs to a subnet | UC4 | R4 |

## Input and Output Format

### Menu 3: VLSM Calculator

Input 1: parent network `<ip>/<prefix>`, for example `192.168.10.0/24`

Input 2: host requirements separated by commas, for example `100, 50, 20, 10`

```
Required  Subnet             Mask             Usable range                      Broadcast
100       192.168.10.0/25    255.255.255.128  192.168.10.1 - 192.168.10.126     192.168.10.127
50        192.168.10.128/26  255.255.255.192  192.168.10.129 - 192.168.10.190   192.168.10.191
20        192.168.10.192/27  255.255.255.224  192.168.10.193 - 192.168.10.222   192.168.10.223
10        192.168.10.224/28  255.255.255.240  192.168.10.225 - 192.168.10.238   192.168.10.239
```

If the parent network has host bits set (for example `192.168.10.5/24`), the app uses its network address and shows "Using network address 192.168.10.0/24".

### Menu 4: IP Membership Checker

Input 1: IPv4 address, for example `192.168.1.40`

Input 2: subnet `<network>/<prefix>`, for example `192.168.1.0/26`

```
192.168.1.40 belongs to 192.168.1.0/26
192.168.1.70 does not belong to 192.168.1.0/26
```

## Data Format

A VLSM allocation is one subnet dictionary plus the host requirement that caused it. `allocate_vlsm()` returns a list of these, in allocation order:

```python
{
    "required": 100,
    "network": "192.168.10.0",
    "prefix": 25,
    "mask": "255.255.255.128",
    "broadcast": "192.168.10.127",
    "first_host": "192.168.10.1",
    "last_host": "192.168.10.126",
    "usable_hosts": 126
}
```

The subnet fields (`network` to `usable_hosts`) have the same format as the dictionary returned by `calculate_subnet()` in Irsyad's module, so both modules share one data format. Addresses are 32-bit integers inside the calculations and dotted decimal only for display.

## Algorithms

### VLSM allocation (R3)

1. Convert the parent address to its network address and compute the parent size, 2^(32 - parent prefix).
2. Sort the host requirements from the largest to the smallest. Equal requirements keep the order the user typed.
3. Set the next free address to the parent network address.
4. For each requirement, find its smallest prefix with `find_prefix_for_hosts()` and compute the subnet size, 2^(32 - prefix).
5. If the next free address plus the subnet size goes beyond the end of the parent network, stop and report that there is not enough address space. No partial result is shown.
6. Otherwise, the subnet starts at the next free address. Calculate its subnet information with `calculate_subnet()`, store it with its requirement, and move the next free address forward by the subnet size.
7. After the last requirement, return every stored subnet.

Because the sizes are allocated from the largest to the smallest, every subnet starts on a correct boundary for its prefix and no two subnets overlap.

### IP membership (R4)

1. Convert the IP address and the subnet network address to integers, and compute the mask from the prefix.
2. The address belongs to the subnet when (IP AND mask) equals (network AND mask).

## Error Messages

| Situation | Message | Use case |
|-----------|---------|----------|
| Empty input | Input cannot be empty | UC3, UC4 |
| IPv4 address is not valid | Invalid IPv4 address | UC3, UC4 |
| Parent prefix is missing, not a number, or outside 1 to 30 | Invalid prefix. Enter a number from 1 to 30 | UC3 |
| A VLSM requirement is not a positive number | Host requirements must be positive numbers | UC3 |
| VLSM requirements do not fit in the parent network | Not enough address space in the parent network | UC3 |
| Subnet in the checker has no `/` or has the wrong format | Invalid subnet. Use the format 192.168.1.0/24 | UC4 |

The app shows the message and returns to the menu. It never stops with an error.

## Code Structure

File: `src/vlsm.py`

| Function | Job | Req |
|----------|-----|-----|
| `allocate_vlsm()` | Allocate non-overlapping subnets in a parent network, from the largest requirement to the smallest | R3 |
| `ip_in_subnet()` | Check whether an IP address belongs to a subnet | R4 |

Functions from other files that this part uses:

| Function | File | Owner |
|----------|------|-------|
| `ip_to_int()`, `parse_cidr()`, `parse_hosts_list()` | `validators.py` | Both |
| `calculate_subnet()`, `find_prefix_for_hosts()`, `prefix_to_mask()`, `int_to_ip()` | `subnet_calc.py` | Irsyad |

## Traceability

| Requirement | Use case | Menu | Main function |
|-------------|----------|------|---------------|
| R3 | UC3 | `3` | `allocate_vlsm()` |
| R4 | UC4 | `4` | `ip_in_subnet()` |