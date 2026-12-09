# Use Cases: VLSMCLI

![Use case diagram](use_case_diagram.png)

The only actor is the **User**, a student or networking beginner who runs the app in the terminal. Wrong input is always handled with an error message, and the app never crashes.

## UC1: Calculate Subnet

- **Actor:** User
- **Requirement:** R1
- **Main steps:**
  1. User chooses the Subnet Calculator
  2. User enters an IPv4 address and a CIDR prefix, for example `192.168.1.10/26`
  3. App checks the input
  4. App calculates the subnet
  5. App shows the network address, subnet mask, broadcast address, first and last usable IP, and number of usable hosts
- **Example result:** `192.168.1.10/26` gives network `192.168.1.0`, mask `255.255.255.192`, broadcast `192.168.1.63`, usable range `192.168.1.1` - `192.168.1.62`, and 62 usable hosts
- **Wrong input:**
  - Invalid IPv4 address (for example `192.168.1.300`): app shows "Invalid IPv4 address"
  - Prefix is not a number or is outside /1 to /30: app shows "Invalid prefix. Enter a number from 1 to 30"
  - Empty input: app shows "Input cannot be empty"

## UC2: Find Subnet for Host Requirement

- **Actor:** User
- **Requirement:** R2
- **Main steps:**
  1. User chooses the Host Requirement Calculator
  2. User enters the number of hosts needed, for example `50`
  3. App checks the input
  4. App finds the smallest prefix that has enough usable hosts
  5. App shows the prefix, subnet mask, and number of usable hosts
- **Example result:** 50 hosts gives `/26`, mask `255.255.255.192`, and 62 usable hosts
- **Wrong input:**
  - Not a number: app shows "Please enter a number"
  - Zero or negative: app shows "Number of hosts must be at least 1"
  - Too large for a /1 to /30 subnet: app shows "Number of hosts is too large"

## UC3: Allocate VLSM Subnets

- **Actor:** User
- **Requirement:** R3
- **Main steps:**
  1. User chooses the VLSM Calculator
  2. User enters the parent network, for example `192.168.10.0/24`
  3. User enters the host requirement of each subnet, for example `100, 50, 20, 10`
  4. App checks the input
  5. App sorts the requirements from largest to smallest
  6. App allocates a non-overlapping subnet for each requirement, one after another from the start of the parent network
  7. App shows the network address, prefix, usable IP range, and broadcast address of each subnet
- **Example result:** the requirements above give `192.168.10.0/25`, `192.168.10.128/26`, `192.168.10.192/27`, and `192.168.10.224/28`
- **Wrong input:**
  - Invalid parent network: app shows "Invalid IPv4 address" or "Invalid prefix. Enter a number from 1 to 30"
  - Host requirement is not a positive number: app shows "Host requirements must be positive numbers"
  - Empty host list: app shows "Input cannot be empty"
  - Requirements do not fit in the parent network (for example `200, 100` in a /24): app shows "Not enough address space in the parent network" and does not show a partial result

## UC4: Check IP Membership

- **Actor:** User
- **Requirement:** R4
- **Main steps:**
  1. User chooses the IP Membership Checker
  2. User enters an IPv4 address, for example `192.168.1.40`
  3. User enters a subnet, for example `192.168.1.0/26`
  4. App checks the input
  5. App compares the address with the subnet range
  6. App shows whether the address belongs to the subnet
- **Example result:** `192.168.1.40` belongs to `192.168.1.0/26`, while `192.168.1.70` does not
- **Wrong input:**
  - Invalid IPv4 address: app shows "Invalid IPv4 address"
  - Invalid subnet format: app shows "Invalid subnet. Use the format 192.168.1.0/24"
  - Empty input: app shows "Input cannot be empty"