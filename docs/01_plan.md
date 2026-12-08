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

The scope is limited to IPv4 and a text-based CLI with clear input validation and error messages. No GUI, database, login, or external API is planned. The team will confirm the exact input formats and calculation rules (for example, handling of /31 and /32 prefixes) during the requirements step.

## SDLC Method

**Waterfall.** The project has a small, well-defined scope and a seven-day development period. Completing each SDLC step in order helps the team maintain consistent requirements, use cases, design, implementation, and testing without unnecessary complexity.

## Members and Tasks

| Member | Tasks |
|--------|-------|
| Irsyad Akbar (Member A) - 5025251243 | Requirements, Design (CLI and Subnet Calculator), Code (Subnet Calculator and Host Requirement Calculator), and testing Matthew's features. |
| Matthew Adrian Putra (Member B) - 5025251252 | Use Case, Design (VLSM Algorithm and IP Checker), Code (VLSM Calculator and IP Membership Checker), and testing Irsyad's features. |
| Both | Plan, Review, Code Integration, Final Testing, README, Slides, and Presentation. |

## Schedule

| Day | Step | Activities | Output |
|-----|------|------------|--------|
| Day 1 (Tue, Dec 8) | Plan and repository setup | Both members define the project scope, features, SDLC method, responsibilities, and schedule, then create the initial repository structure. | `docs/01_plan.md`, initial repository structure |
| Day 2 (Wed, Dec 9) | Requirements & Use Case | Irsyad writes requirements (R1-R4). Matthew creates the use case diagram and descriptions based on the requirements. Both review the documents. | `docs/02_requirements.md`, `docs/03_use_case/use_case_diagram.png`, `docs/03_use_case/use_cases.md` |
| Day 3 (Thu, Dec 10) | Design | Irsyad designs the CLI and subnet modules. Matthew designs the VLSM algorithm and IP checker. Both agree on the program structure. | `docs/04_design.md` |
| Day 4 (Fri, Dec 11) | Code | Irsyad implements the Subnet Calculator and Host Requirement Calculator. Matthew implements the VLSM Calculator and IP Membership Checker. | Initial source code in `src/` |
| Day 5 (Sat, Dec 12) | Code & Integration | Both members complete their modules, integrate the features, and ensure the application works as a whole. | Integrated application, draft `README.md` |
| Day 6 (Sun, Dec 13) | Test | Both members perform cross-testing, integration testing, bug fixing, and retesting. | `docs/05_testing.md`, actual test results |
| Day 7 (Mon, Dec 14) | Finalization | Both members finalize documentation, README, presentation slides, and demo preparation. | Final `README.md`, `docs/slides.pdf`, complete repository |
| Tue, Dec 15 | Presentation | Both members present and demonstrate the completed application, including invalid input handling, and answer questions. | Live demo and Q&A |

Both members will commit and push completed work from their own GitHub accounts throughout the week to the repository provided by the evaluator. The project should be complete by Monday, December 14, 2026, with every requirement tested and both members ready to explain the full project on Tuesday, December 15, 2026.