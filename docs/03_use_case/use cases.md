# Use Cases: VLSMCLI

![Use case diagram](use_case_diagram.png)

The only actor is the **User**, a student or networking beginner who
runs the application in the terminal. The user interacts with VLSMCLI
through the main menu. The application validates input and displays a
clear error message when an input is invalid.

## UC1: Calculate Subnet

-   **Actor:** User
-   **Requirement:** R1

### Main Flow

1.  User chooses **Subnet Calculator** from the main menu.
2.  User enters an IPv4 address and CIDR prefix, for example
    `192.168.1.10/26`.
3.  App validates the input.
4.  App calculates the subnet information.
5.  App displays the network address, subnet mask, broadcast address,
    first and last usable IP, total addresses, and number of usable
    hosts.
6. App asks whether the user wants to see the Binary Breakdown.
   If the user chooses Yes, follow A1. If the user chooses No
   or presses Enter, follow A2.

### Alternative Flow

-   **A1 -- User chooses Yes:**
    1.  User enters `y` or `yes`.
    2.  App displays the binary representation of the address, subnet
        mask, and network address.
    3.  App distinguishes the network bits from the host bits and shows
        the prefix, network-bit count, and host-bit count.
    4.  App returns to the main menu.
-   **A2 -- User chooses No:**
    1.  User enters `n`, `no`, or presses Enter.
    2.  App skips the Binary Breakdown.
    3.  App returns to the main menu.

### Exception Flow

-   **E1 -- Invalid IPv4 address:** If the user enters an invalid
    address, for example `192.168.1.300`, the app displays
    `Invalid IPv4 address`.
-   **E2 -- Invalid prefix:** If the prefix is not a number or is
    outside `/1` to `/30`, the app displays
    `Invalid prefix. Enter a number from 1 to 30`.
-   **E3 -- Empty input:** If the required input is empty, the app
    displays `Input cannot be empty`.
-   **E4 -- Invalid Binary Breakdown response:** If the user enters an
    unsupported response, for example `maybe`, the app displays
    `Please type 'y' or 'yes' for Yes, or 'n' or 'no' for No.` and asks
    the user again.

### Example Result

The input `192.168.1.10/26` gives:

-   Network: `192.168.1.0`
-   Subnet mask: `255.255.255.192`
-   Broadcast: `192.168.1.63`
-   Usable IP range: `192.168.1.1` - `192.168.1.62`
-   Total addresses: `64`
-   Usable hosts: `62`

## UC2: Find Subnet for Host Requirement

-   **Actor:** User
-   **Requirement:** R2

### Main Flow

1.  User chooses **Host Requirement** from the main menu.
2.  User enters the number of usable hosts needed, for example `50`.
3.  App validates the input.
4.  App finds the smallest supported subnet prefix that can accommodate
    the required number of usable hosts.
5.  App displays the required host count, CIDR prefix, subnet mask,
    total addresses, and number of usable hosts.
6.  App returns to the main menu.

### Exception Flow

-   **E1 -- Input is not a number:** The app displays
    `Please enter a number`.
-   **E2 -- Host count is zero or negative:** The app displays
    `Number of hosts must be at least 1`.
-   **E3 -- Host requirement is too large:** If the requested number
    cannot fit within the supported `/1` to `/30` prefix range, the app
    displays `Number of hosts is too large`.
-   **E4 -- Empty input:** The app displays `Input cannot be empty`.

### Example Result

A requirement of `50` usable hosts gives:

-   CIDR prefix: `/26`
-   Subnet mask: `255.255.255.192`
-   Total addresses: `64`
-   Usable hosts: `62`

## UC3: Allocate VLSM Subnets

-   **Actor:** User
-   **Requirement:** R3

### Main Flow

1.  User chooses **VLSM Allocator** from the main menu.
2.  User enters the parent network, for example `192.168.10.0/24`.
3.  User enters the host requirement for each subnet as a
    comma-separated list, for example `100, 50, 20, 10`.
4. App validates the parent network and host requirements.
   If the parent address contains host bits, follow A1.
   Otherwise, continue to step 5.
5.  App sorts the host requirements from largest to smallest.
6.  App calculates the smallest suitable subnet for each requirement and
    allocates the subnet blocks inside the parent network. Each block is
    aligned to a valid CIDR boundary and does not overlap with another
    allocated block.
7.  App displays an allocation table containing each host requirement,
    subnet address and prefix, subnet mask, usable IP range, and
    broadcast address.
8.  App displays an **Allocation Bar** to summarize the proportion of
    allocated and free addresses.
9.  App displays a **Split Tree** to show the hierarchical CIDR blocks,
    including allocated subnets and free blocks.
10. App returns to the main menu.

### Alternative Flow

-   **A1 -- Parent network input contains host bits:**
    1.  The user enters a valid IPv4 address and prefix that identify a
        parent network, but the address contains host bits, for example
        `192.168.10.10/24`.
    2.  App normalizes the address to the corresponding network address,
        `192.168.10.0/24`, and displays a notice.
    3.  App continues the VLSM allocation using the normalized parent
        network, starting from Main Flow step 5.

### Exception Flow

-   **E1 -- Invalid IPv4 address:** The app displays
    `Invalid IPv4 address`.
-   **E2 -- Invalid or unsupported prefix:** If the prefix is not a
    number or is outside `/1` to `/30`, the app displays
    `Invalid prefix. Enter a number from 1 to 30`.
-   **E3 -- Invalid parent-network format:** If the parent network is
    not entered in CIDR format, the app displays
    `Invalid subnet. Use the format 192.168.1.0/24`.
-   **E4 -- Invalid host requirements:** If the list contains a
    non-number, zero, a negative number, or an empty list item, the app
    displays `Host requirements must be positive numbers`.
-   **E5 -- Empty input:** If the parent-network or host-requirement
    input is empty, the app displays `Input cannot be empty`.
-   **E6 -- Insufficient address space:** If all requirements do not fit
    in the parent network, for example `200, 100` in a `/24`, the app
    displays `Not enough address space in the parent network` and does
    not display a partial allocation result.

### Example Result

The requirements `100, 50, 20, 10` in `192.168.10.0/24` give:

    Host Requirement Allocated Subnet
  ------------------ ---------------------
                 100 `192.168.10.0/25`
                  50 `192.168.10.128/26`
                  20 `192.168.10.192/27`
                  10 `192.168.10.224/28`

The app also displays the Allocation Bar and Split Tree for these
results.

## UC4: Check IP Membership

-   **Actor:** User
-   **Requirement:** R4

### Main Flow

1.  User chooses **IP Membership Checker** from the main menu.
2.  User enters an IPv4 address, for example `192.168.1.40`.
3.  User enters a subnet in CIDR format, for example `192.168.1.0/26`.
4.  App validates the input.
5.  App compares the IPv4 address with the specified subnet range.
6. If the address belongs to the subnet, the app displays
   that the address belongs to the subnet. Otherwise, follow A1.
7.  App returns to the main menu.

### Alternative Flow

-   **A1 -- IP address does not belong to the subnet:**
    1.  After comparing the address with the subnet range, the app
        determines that the address is outside the subnet.
    2.  App displays that the address does not belong to the specified
        subnet.
    3.  App continues to Main Flow step 7.

### Exception Flow

-   **E1 -- Invalid IPv4 address:** The app displays
    `Invalid IPv4 address`.
-   **E2 -- Invalid subnet format:** If the subnet is not entered in the
    required CIDR format, the app displays
    `Invalid subnet. Use the format 192.168.1.0/24`.
-   **E3 -- Invalid or unsupported prefix:** If the prefix is not
     a number or is outside `/1` to `/30`, the app displays
    `Invalid prefix. Enter a number from 1 to 30`.
-   **E4 -- Empty input:** If the IPv4 address or subnet input is empty,
    the app displays `Input cannot be empty`.

### Example Result

-   `192.168.1.40` belongs to `192.168.1.0/26`.
-   `192.168.1.70` does not belong to `192.168.1.0/26`.

**Important Note:** The network address and broadcast address are also
considered part of the subnet for this membership check. They are
included in the subnet range even though they are not usable host
addresses.
