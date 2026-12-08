# Project Plan: VLSMCLI

## Problem and Users

Manual IPv4 subnetting and Variable Length Subnet Mask (VLSM) calculations are time-consuming and error-prone, especially when networks have different host requirements. VLSMCLI is a simple command-line application that helps computer science students and networking beginners perform accurate subnet calculations and allocate IPv4 address space efficiently.

## Planned Features

| Feature | Description |
|---|---|
| Subnet Calculator | Calculate the network address, subnet mask, broadcast address, usable IP range, and usable host count from an IPv4 address and CIDR prefix. |
| Host Requirement Calculator | Determine the smallest suitable subnet prefix, subnet mask, and usable host capacity for a given host requirement. |
| VLSM Calculator | Allocate non-overlapping subnets within a parent network based on different host requirements, starting with the largest requirement. Reject allocations that exceed the available address space. |
| IP Membership Checker | Check whether an IPv4 address belongs to a specified subnet. |

## SDLC Method

**Waterfall.** The project has a small, well-defined scope and a seven-day development period. Completing each SDLC step in order helps the team maintain consistent requirements, use cases, design, implementation, and testing without unnecessary complexity.

## Members and Tasks

| Member | Tasks |
|--------|-------|
| Irsyad Akbar - 5025251243 | Requirements, Design (CLI and Subnet Calculator), Code (Subnet Calculator and Host Requirement Calculator), Testing |
| Matthew Adrian Putra - 5025251252 | Use Case, Design (VLSM Algorithm and IP Checker), Code (VLSM Calculator and IP Membership Checker), Testing |
| Both | Plan, Review, Code Integration, Final Testing, Presentation |

## Schedule

| Day | Step | Activities | Output |
|-----|------|------------|--------|
| Day 1 (Dec 8) | Plan | Both members define the project scope, features, SDLC method, responsibilities, and schedule. | 01_plan.md |
| Day 2 (Dec 9) | Requirements & Use Case | Member A writes requirements (R1–R4). Member B creates the use case diagram and descriptions based on the requirements. Both review the documents. | 02_requirements.md, 03_use_case/ |
| Day 3 (Dec 10) | Design | Member A designs the CLI and subnet modules. Member B designs the VLSM algorithm and IP checker. Both agree on the program structure. | 04_design.md |
| Day 4 (Dec 11) | Code | Member A implements Subnet Calculator and Host Requirement Calculator. Member B implements VLSM Calculator and IP Membership Checker. | Initial source code |
| Day 5 (Dec 12) | Code & Integration | Both members complete their modules, integrate the features, and ensure the application works as a whole. | Integrated application |
| Day 6 (Dec 13) | Test | Both members perform cross-testing, integration testing, bug fixing, and retesting. | 05_testing.md |
| Day 7 (Dec 14) | Finalization | Both members finalize documentation, README, presentation slides, and demo preparation. | README.md, slides.pdf |
| Demo (Dec 15) | Presentation | Both members present and demonstrate the completed application. | Final Demo |
