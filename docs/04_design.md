# Design: VLSMCLI

VLSMCLI is a Python command-line application for IPv4 subnet calculation and VLSM allocation. This document defines its menu, terminal interface, input/output, calculation rules, data storage, and source-code structure.

## 1. Commands or Menus

VLSMCLI runs in a terminal. The user selects one of the four features from the main menu.

### 1.1 Welcome Screen and Main Menu

The application starts with a large ASCII wordmark. Rich styles and centers the wordmark, while the terminal's font size remains controlled by the user's terminal settings.

```text
█   █  █       ████  █   █   ████  █      █████
█   █  █      █      ██ ██  █      █        █
█   █  █      █      █ █ █  █      █        █
█   █  █       ███   █   █  █      █        █
 █ █   █          █  █   █  █      █        █
 █ █   █          █  █   █  █      █        █
  █    █████  ████   █   █   ████  █████  █████

                 IPv4 SUBNETTING TOOLKIT
              Calculate. Allocate. Understand.
```

After the welcome screen, the application displays the main menu:

```text
╭──────────────────────────────────────────────────────────────╮
│                         MAIN MENU                             │
├────────┬───────────────────────────────┬───────────────────────┤
│ Option │ Feature                       │ Description           │
├────────┼───────────────────────────────┼───────────────────────┤
│   1    │ Subnet Calculator              │ Calculate subnet info │
│   2    │ Host Requirement               │ Find the smallest fit│
│   3    │ VLSM Allocator                  │ Allocate subnet blocks│
│   4    │ IP Membership Checker          │ Check subnet membership│
│   0    │ Exit                           │ Close the application│
╰────────┴───────────────────────────────┴───────────────────────╯

Select an option:
```

| Menu | What it does | Example | Use Case | Requirement |
|:---:|---|---|:---:|:---:|
| `1` | Calculate IPv4 subnet information. | `1` → `192.168.1.10/26` | UC1 | R1 |
| `2` | Find the smallest subnet for a required number of usable hosts. | `2` → `50` | UC2 | R2 |
| `3` | Divide a parent network into non-overlapping VLSM subnets. | `3` → `192.168.10.0/24`; `100, 50, 20, 10` | UC3 | R3 |
| `4` | Check whether an IPv4 address belongs to a subnet. | `4` → `192.168.1.40`; `192.168.1.0/26` | UC4 | R4 |
| `0` | Close the application. | `0` | — | — |

After a calculation, the application displays the result and returns to the main menu. Selecting `0` closes the application.

## 2. Terminal UI Design

The interface uses **Rich** for terminal presentation. Rich provides styled text, panels, tables, prompts, and hierarchical trees. Presentation and calculation logic are kept separate through clearly named functions, even though all functions are stored in one Python source file.

### 2.1 Visual Identity and Layout

- **Application title:** A large `VLSMCLI` ASCII wordmark at startup.
- **Tagline:** `IPv4 SUBNETTING TOOLKIT` with a short description.
- **Layout:** A centered welcome panel, clearly separated menu options, and grouped result panels.
- **Output:** Tables for exact network values; panels for summaries and status messages.
- **Terminal width:** The allocation bar adapts to the available terminal width. Tables and long tree labels should remain readable in a typical desktop terminal.

The design assumes a dark terminal theme. Rich detects the terminal's available color capabilities; the application must remain understandable when color is unavailable.

### 2.2 Color and Visual Rules

| Use | Visual treatment | Meaning |
|---|---|---|
| Primary | Cyan or blue | Application identity, headings, selected menu |
| Accent | Yellow | Input prompts, important values, warnings |
| Success | Green with `✓` and a message | Calculation or allocation completed |
| Error | Red with `✖` and an explanation | Invalid input or failed calculation |
| Neutral | White and dim grey | Main content, secondary information, hints |
| Free address space | Grey or a neutral pattern | Addresses not allocated to a subnet |

Color is never the only way to communicate a status. Status messages also use a symbol and descriptive text.

### 2.3 UI/UX Principles Applied

The interface follows the UI/UX principles covered in the course material.

| Principle | Application in VLSMCLI |
|---|---|
| Visual hierarchy | The large application title is most prominent, followed by section headings, menu options, and result details. |
| Consistency | The same labels, table structure, spacing, and status colors are used across all features. |
| Contrast | Important text and values use clear foreground colors against the terminal background. |
| Grouping and alignment | Related inputs and outputs are grouped in panels; values are aligned in tables. |
| Whitespace | Spacing separates the welcome screen, menu, input prompts, and results. |
| Typography | A monospace terminal font is retained; ASCII art, bold text, and dim hints create hierarchy. |
| Colour | A small palette is used consistently; errors and success states also include symbols and text. |
| Accessibility | The application avoids color-only status, uses descriptive labels, and provides readable text output without decorative symbols being essential. |

### 2.4 UX Behavior

- Use familiar networking terms such as **Parent Network**, **Required Hosts**, **Subnet Mask**, **Broadcast Address**, and **Usable Host Range**.
- Show an input example beside or below each prompt so users do not need to memorize formats.
- Validate input before performing a calculation or allocating subnets.
- Show errors in plain language and explain the expected input where possible.
- Return to the main menu after each feature so the user can continue or exit.
- Use a success message after a completed calculation. Do not show a fake progress animation for calculations that finish immediately.
- For R1, show the main subnet result first and offer the Binary Breakdown as an optional detail. Keep it hidden unless the user asks to see it (progressive disclosure).
- Do not display partial VLSM results if the requested subnets do not fit in the parent network.

These behaviors support visibility of system status, consistency, error prevention, recognition rather than recall, user control, and help users recover from errors.

### 2.5 VLSM Allocation Visualizations (R3)

After a successful VLSM allocation, the application displays the exact allocation table followed by two visual summaries:

1. **Allocation bar:** A horizontal bar showing how the parent network's address space is divided between allocated subnets and free address space.
2. **Split tree:** A hierarchical view showing how the parent network is split into CIDR blocks, where allocated subnets and free blocks are located.

These are two ways to present the result of R3. They do not add a new requirement, change the allocation algorithm, or store additional data.

#### Allocation Bar

The bar is proportional to the number of **total addresses** in each block, including network and broadcast addresses. It also shows the number and percentage of allocated and free addresses.

Example: parent network `192.168.1.0/24`, with host requirements `50, 25, 10, 2`.

```text
Allocation
parent 192.168.1.0/24   subnets 4   allocated 116 of 256 (45.3%)   free 140

████████████████▓▓▓▓▓▓▓▓▒▒▒▒░···································
```

Legend:
- `█` Subnet 1 `/26` — 64 addresses (25.00%)
- `▓` Subnet 2 `/27` — 32 addresses (12.50%)
- `▒` Subnet 3 `/28` — 16 addresses (6.25%)
- `░` Subnet 4 `/30` — 4 addresses (1.56%)
- `·` Free — 140 addresses (54.69%)

The example bar uses 64 character cells for a `/24` parent network, so the segment lengths are proportional to the address counts.

The bar is a visual overview. The allocation table remains the source of exact network addresses, prefixes, masks, and host ranges. If a very small block cannot be represented precisely at the current terminal width, its exact size remains visible in the table and legend.

#### Split Tree

The tree shows the parent network, the binary CIDR splits needed to reach each allocated subnet, and the remaining free blocks. It displays subnet blocks, not individual IP addresses.

Example:

```text
192.168.1.0/24  Parent
├── 192.168.1.0/25
│   ├── 192.168.1.0/26    Subnet 1  Allocated
│   └── 192.168.1.64/26
│       ├── 192.168.1.64/27   Subnet 2  Allocated
│       └── 192.168.1.96/27
│           ├── 192.168.1.96/28   Subnet 3  Allocated
│           └── 192.168.1.112/28
│               ├── 192.168.1.112/29
│               │   ├── 192.168.1.112/30  Subnet 4  Allocated
│               │   └── 192.168.1.116/30  Free
│               └── 192.168.1.120/29  Free
└── 192.168.1.128/25  Free
```

The tree is generated from the final allocation results. Each split divides one CIDR block into two equal child blocks with a prefix one bit longer. A branch is marked as allocated when it exactly matches an allocated subnet; a branch with no allocated subnet inside it is marked as free. The tree is a static terminal view, not an interactive expand/collapse control.

### 2.6 Optional Binary Breakdown (R1)

The Subnet Calculator provides an optional **Binary Breakdown** after showing the main subnet result. It explains how the entered IPv4 address and subnet mask produce the network address.

The breakdown is hidden by default. After the main result, the application asks:

```text
Show binary breakdown? [y/N]:
```

- If the user enters `y`, the application displays the binary breakdown.
- If the user enters `n` or presses Enter, the application skips the breakdown and returns to the main menu.
- The breakdown is a static explanation. Selecting individual bits or showing interactive bit weights is outside the project scope.

Example for `192.168.1.37/26`:

```text
BINARY BREAKDOWN
Blue  = network bits     Yellow = host bits

                 Octet 1   Octet 2   Octet 3   Octet 4
Address (A)      11000000  10101000  00000001  00 | 100101
Subnet Mask (M)  11111111  11111111  11111111  11 | 000000
Network (N)      11000000  10101000  00000001  00 | 000000

Prefix: /26
Network bits: 26
Host bits:     6
```

Rich applies the network-bit and host-bit styles to the corresponding bit positions. The vertical separator marks the boundary between the 26 network bits and the 6 host bits. The four octets remain separated so the user can relate the binary values to the dotted-decimal IPv4 address.

The binary view is an explanation of the R1 result. It does not change the subnet calculation, add a new requirement, or affect the output when skipped.

The allocation bar and split tree are displayed only after the entire VLSM allocation succeeds. If the parent network does not have enough address space, the application shows an error and no partial allocation visualization.

## 3. Input and Output Format

The application supports IPv4 only and accepts CIDR prefixes from `/1` to `/30`. IPv6, `/31`, and `/32` prefixes are outside the project scope. Network and broadcast addresses are not counted as usable host addresses.

### 3.1 Calculate Subnet (R1)

**Input:** An IPv4 address with a CIDR prefix, for example `192.168.1.10/26`.

**Output:**

```text
SUBNET CALCULATION RESULT

Input Address  : 192.168.1.10/26
Network        : 192.168.1.0/26
Subnet Mask    : 255.255.255.192
Broadcast      : 192.168.1.63
First Host     : 192.168.1.1
Last Host      : 192.168.1.62
Total Addresses: 64
Usable Hosts   : 62
```

The application calculates and displays the subnet information for the entered address and prefix.

After displaying the main result, the application asks whether the user wants to see the optional Binary Breakdown described in Section 2.6. The user can skip it without losing or changing the calculation result.

### 3.2 Find Subnet for Host Requirement (R2)

**Input:** A positive whole number of required usable hosts, for example `50`.

**Output:**

```text
HOST REQUIREMENT RESULT

Required Hosts : 50
CIDR Prefix    : /26
Subnet Mask    : 255.255.255.192
Total Addresses: 64
Usable Hosts   : 62
```

The application selects the smallest supported subnet that can provide at least the requested number of usable hosts.

### 3.3 Allocate VLSM Subnets (R3)

**Input:**

1. A parent IPv4 network in CIDR notation, for example `192.168.10.0/24`.
2. Positive whole-number host requirements separated by commas, for example `100, 50, 20, 10`.

**Output:**

```text
VLSM ALLOCATION RESULT

Required  Subnet                 Mask               Usable Range                       Broadcast
100       192.168.10.0/25      255.255.255.128    192.168.10.1 - 192.168.10.126      192.168.10.127
50        192.168.10.128/26    255.255.255.192    192.168.10.129 - 192.168.10.190    192.168.10.191
20        192.168.10.192/27    255.255.255.224    192.168.10.193 - 192.168.10.222    192.168.10.223
10        192.168.10.224/28    255.255.255.240    192.168.10.225 - 192.168.10.238    192.168.10.239
```

The application sorts host requirements from largest to smallest before allocation. Requirements with equal values keep their original input order. The application assigns display labels (`Subnet 1`, `Subnet 2`, and so on) in allocation order; users do not need to enter subnet names.

If the entered parent network contains host bits, the application normalizes it to its network address and informs the user. For example, `192.168.10.5/24` is treated as `192.168.10.0/24`.

After successful allocation, the application displays the allocation summary, bar, and split tree described in Section 2.5.

### 3.4 Check IP Membership (R4)

**Input:**

1. An IPv4 address, for example `192.168.1.40`.
2. A subnet in CIDR notation, for example `192.168.1.0/26`.

**Output:**

```text
IP MEMBERSHIP RESULT

IP Address : 192.168.1.40
Subnet     : 192.168.1.0/26
Result     : ✓ IP belongs to this subnet.

IP Address : 192.168.1.70
Subnet     : 192.168.1.0/26
Result     : ✖ IP does not belong to this subnet.
```

The application checks whether the IP address is within the subnet's full address range, including the network and broadcast addresses. This checks subnet membership, not whether the address is a usable host address.

## 4. Calculation Rules and Algorithms

### 4.1 Subnet Calculation (R1)

1. Validate the IPv4 address and CIDR prefix.
2. Use Python's built-in `ipaddress` module to interpret the address and prefix.
3. Determine the subnet mask, network address, and broadcast address.
4. Determine the first and last usable host addresses (`network + 1` and `broadcast - 1`).
5. Calculate the total address count and usable host capacity.
6. Display the subnet information.
7. If requested, convert the address, subnet mask, and network address into four 8-bit binary octets and display the optional Binary Breakdown. This step only formats the already-calculated values for explanation.

For prefixes `/1` to `/30`:

- Total addresses = `2^(32 - prefix)`
- Usable hosts = `total addresses - 2`

### 4.2 Host Requirement Calculation (R2)

1. Validate that the required host count is a positive whole number.
2. Check supported prefixes from `/30` toward `/1`.
3. Select the first prefix whose usable host capacity is at least the requested host count.
4. Display the prefix, subnet mask, total addresses, and usable host capacity.
5. If no supported prefix can accommodate the requirement, display an error message.

### 4.3 VLSM Allocation (R3)

1. Validate the parent network and every host requirement.
2. Normalize the parent network to its network address and determine its address range.
3. Sort host requirements from largest to smallest. Requirements with equal values keep their original input order.
4. Find the smallest suitable prefix for each requirement using the host requirement calculation.
5. Set the next available address to the first address of the parent network.
6. For each requirement, align the next available address to the required subnet block boundary and calculate the subnet address range.
7. If the subnet would exceed the parent network's address range, stop and report that there is not enough address space. Do not display partial allocation results.
8. Otherwise, save the subnet result and move to the next available address.
9. Display the allocation table, address-space summary, allocation bar, and split tree.

Allocating larger subnet blocks first and aligning each block to its boundary prevents overlap and ensures that each subnet has a valid network address. The bar and tree are generated from these results and do not perform a separate allocation.

### 4.4 IP Membership Check (R4)

1. Validate the IPv4 address and subnet in CIDR notation.
2. Normalize the subnet to its network address.
3. Determine the subnet's network and broadcast addresses.
4. Check whether the given IP address is between the network address and broadcast address, inclusive.
5. Display whether the IP belongs to the subnet.

## 5. Data Storage and Shared Data Format

VLSMCLI uses **in-memory storage** only. Input values and calculation results are held temporarily in Python data structures while the application is running. The application does not save calculation history to a text file, CSV file, JSON file, or database. The temporary data is lost when the application closes.

### 5.1 Shared Subnet Result

The `calculate_subnet()` function returns one dictionary using the following field names. These names form the shared data contract between the subnet-calculation and VLSM-allocation functions in `vlsmcli.py`.

```json
{
  "network": "192.168.1.0",
  "prefix": 26,
  "subnet_mask": "255.255.255.192",
  "broadcast": "192.168.1.63",
  "first_usable_host": "192.168.1.1",
  "last_usable_host": "192.168.1.62",
  "total_addresses": 64,
  "usable_hosts": 62
}
```

### 5.2 VLSM Allocation Record

The `allocate_vlsm()` function returns a list of allocation records. Each record contains the same subnet fields returned by `calculate_subnet()`, plus `required_hosts` to identify the host requirement for that subnet.

```json
{
  "required_hosts": 50,
  "network": "192.168.1.0",
  "prefix": 26,
  "subnet_mask": "255.255.255.192",
  "broadcast": "192.168.1.63",
  "first_usable_host": "192.168.1.1",
  "last_usable_host": "192.168.1.62",
  "total_addresses": 64,
  "usable_hosts": 62
}
```

The field names and value types must remain consistent across the related functions. `allocate_vlsm()` reuses `calculate_subnet()` rather than creating a different subnet-result format. The allocation table, allocation bar, and split tree are rendered from the same list of allocation records.

These examples describe temporary Python data structures; they are not JSON files written to disk. IPv4 calculations use Python's `ipaddress` module, and results are formatted as dotted-decimal strings for display.

## 6. Code Structure

The application uses **one Python source file: `src/vlsmcli.py`**. All features are implemented as separate, clearly named functions in that file. This follows the Final Project Guide's example structure (`src/todo.py`) and its instruction to split code into functions. The guide provides an example rather than an explicit ban on multiple source files; this project chooses one source file to keep the implementation and integration simple.

The project documents remain separate files as required by the repository structure. Only the Python application code is kept in one file.

```text
project/
├── README.md
├── docs/
│   ├── 01_plan.md
│   ├── 02_requirements.md
│   ├── 03_use_case/
│   │   ├── use_case_diagram.png
│   │   └── use_cases.md
│   ├── 04_design.md
│   ├── 05_testing.md
│   └── slides.pdf
└── src/
    └── vlsmcli.py
```

`ipaddress` is part of Python's standard library. `rich` is the only third-party runtime dependency. The README must explain how to install it and run the application:

```bash
python -m pip install rich
python src/vlsmcli.py
```

### 6.1 Function Organization

The functions in `vlsmcli.py` should be grouped with clear comment headings:

1. Imports and Rich console setup.
2. User-interface functions.
3. Input-validation functions.
4. Subnet and host-requirement calculation functions.
5. VLSM allocation functions.
6. IP membership function.
7. Main menu and application entry point.

The file ends with the standard entry-point check:

```python
if __name__ == "__main__":
    main()
```

### 6.2 Function Responsibilities

| Function | Job | Requirement | Owner |
|---|---|:---:|---|
| `main()` | Run the application loop and dispatch the selected menu option. | R1–R4 | Both |
| `show_banner()` | Display the large VLSMCLI wordmark and tagline. | R1–R4 | Member A |
| `display_menu()` | Display the formatted main menu. | R1–R4 | Member A |
| `show_subnet_result()` | Present the subnet calculation result. | R1 | Member A |
| `render_binary_breakdown()` | Optionally display the address, subnet mask, and network address in binary, with network bits and host bits distinguished. | R1 | Member A |
| `show_host_requirement_result()` | Present the recommended prefix and host capacity. | R2 | Member A |
| `show_vlsm_result()` | Present the VLSM allocation table and summary. | R3 | Member B |
| `render_allocation_bar()` | Visualize allocated and free address space as a proportional bar. | R3 | Member B |
| `render_allocation_tree()` | Visualize the parent network's CIDR splits, allocated subnets, and free blocks. | R3 | Member B |
| `show_ip_membership_result()` | Present the IP membership result. | R4 | Member B |
| `show_error()` | Display readable validation and calculation errors. | R1–R4 | Both |
| `parse_ipv4_address()` | Validate and parse an IPv4 address. | R1, R4 | Both |
| `parse_cidr()` | Validate and parse an IPv4 address with a CIDR prefix. | R1, R3, R4 | Both |
| `parse_positive_int()` | Validate a positive whole number. | R2, R3 | Both |
| `parse_hosts_list()` | Validate a comma-separated list of host requirements. | R3 | Member B |
| `calculate_subnet()` | Calculate network, mask, broadcast, usable range, and host capacity. | R1, R3 | Member A |
| `find_prefix_for_hosts()` | Find the smallest subnet that supports the requested usable hosts. | R2, R3 | Member A |
| `allocate_vlsm()` | Allocate non-overlapping subnets inside a parent network. | R3 | Member B |
| `ip_in_subnet()` | Check whether an IPv4 address belongs to a subnet. | R4 | Member B |

### 6.3 Integration and Shared Responsibilities

- Member A implements the welcome screen, main menu, subnet calculator, host-requirement calculator, and binary breakdown functions.
- Member B implements the VLSM allocator, allocation bar, split tree, and IP membership checker functions.
- Both members agree on the shared input-validation functions and the subnet-result data format before integration.
- `allocate_vlsm()` reuses `parse_cidr()`, `parse_hosts_list()`, `find_prefix_for_hosts()`, and `calculate_subnet()` from the same file.
- `ip_in_subnet()` reuses `parse_ipv4_address()` and `parse_cidr()` from the same file.
- Both members review and test the complete `vlsmcli.py` file after integration.

To reduce merge conflicts, each member should edit only their assigned function groups. Shared functions and the `main()` integration are reviewed together. The final repository contains one application source file, `src/vlsmcli.py`.

## 7. Input Error Handling

The application validates all user input before calculation. It displays a clear message, does not crash on expected input errors, and returns the user to the main menu.

| Situation | Error message |
|---|---|
| Empty input | `Input cannot be empty` |
| Invalid IPv4 address | `Invalid IPv4 address` |
| Prefix is not a number or is outside `/1` to `/30` | `Invalid prefix. Enter a number from 1 to 30` |
| Invalid subnet format in IP checker | `Invalid subnet. Use the format 192.168.1.0/24` |
| Host count is not a number | `Please enter a number` |
| Host count is zero or negative | `Number of hosts must be at least 1` |
| VLSM host requirement is not a positive number | `Host requirements must be positive numbers` |
| Host requirement exceeds the supported capacity | `Number of hosts is too large` |
| VLSM requirements do not fit in the parent network | `Not enough address space in the parent network` |
| Invalid menu option | `Invalid menu option. Please select 0 to 4` |

Expected input errors are shown as a styled message with an error symbol and a short correction hint. A Python traceback is not shown for normal invalid user input.

## 8. Requirement Traceability

| Requirement | Use Case | Menu | Calculation Function | Presentation |
|:---:|---|:---:|---|---|
| R1 | UC1: Calculate Subnet | `1` | `calculate_subnet()` | `show_subnet_result()`, optional `render_binary_breakdown()` |
| R2 | UC2: Find Subnet for Host Requirement | `2` | `find_prefix_for_hosts()` | `show_host_requirement_result()` |
| R3 | UC3: Allocate VLSM Subnets | `3` | `allocate_vlsm()` | `show_vlsm_result()`, `render_allocation_bar()`, `render_allocation_tree()` |
| R4 | UC4: Check IP Membership | `4` | `ip_in_subnet()` | `show_ip_membership_result()` |

## 9. References

- Final Project Guide, Step 4: Design, pp. 13–14; Step 5: Code, p. 15.
- *Introduction to UI/UX Design*, Software Engineering Lab, Informatics Department, Institut Teknologi Sepuluh Nopember.
- Rich documentation: [Introduction](https://rich.readthedocs.io/en/stable/introduction.html), [Console API](https://rich.readthedocs.io/en/stable/console.html), [Text](https://rich.readthedocs.io/en/stable/text.html), [Panel](https://rich.readthedocs.io/en/stable/panel.html), [Table](https://rich.readthedocs.io/en/stable/tables.html), and [Tree](https://rich.readthedocs.io/en/stable/tree.html).
- Python documentation: [`ipaddress` module](https://docs.python.org/3/library/ipaddress.html).
