# Testing: VLSMCLI

## Test Information

| Item | Details |
|---|---|
| Project | FP_KPPL — VLSMCLI |
| Testers | Irsyad (Member A) and Matthew Adrian Putra (Member B) |
| Date | Sunday, December 13, 2026 |
| Application | Python CLI using the Rich library |
| Main entry point | `src/main.py` |
| Environments | Windows; Python 3.13 virtual environment (Member A), Windows; Python 3.14 virtual environment with `rich` (Matthew), and a fresh temporary virtual environment created from a clean Git clone for additional verification |
| Repository | `https://github.com/2627-Gasal-KPPL/kpplb_group12_calculatorVLSM` |
| Tested commit | `5b50bfa` on branch `main` (cloned from the GitHub remote for additional verification) |

## Scope and Testing Notes

The test IDs follow the Internal Testing Workbook Day 6 (T01–T45). The functional results combine the shared testing workbook, Matthew's cross-testing notes, and the additional T38 screenshot.

During cross-testing, two setup/repository issues were identified: the VLSM module filename had a capitalization mismatch, and the repository did not yet contain a root-level dependency file. These were corrected in commit `5b50bfa` and verified separately from the functional test cases. The additional checks are labelled AV1 and AV2 below; they are not included in the T01–T45 functional test count.

## Test Cases (Run 1)

### R1 — Subnet Calculator

| ID | Req | Input | Expected result | Actual result | Result |
|---|---|---|---|---|---|
| T01 | R1 | `192.168.1.37/26`; binary breakdown `n` | Network `192.168.1.0/26`; mask `255.255.255.192`; broadcast `192.168.1.63`; first/last host `192.168.1.1–192.168.1.62`; 64 total and 62 usable addresses. | The displayed network, mask, broadcast, host range, total addresses, and usable hosts matched the expected values. Completion message appeared. | Pass |
| T02 | R1 | `192.168.1.999/26` | Reject invalid IPv4 address without showing a result table or crashing. | `Invalid IPv4 address` was displayed; no result table appeared. | Pass |
| T03 | R1 | Empty IPv4/CIDR input | Display `Input cannot be empty`. | `Input cannot be empty` was displayed. | Pass |
| T04 | R1 | `192.168.1.37` | Reject missing CIDR prefix and show the required subnet format. | `Invalid subnet. Use the format 192.168.1.0/24` was displayed. | Pass |
| T05 | R1 | `192.168.1.1/0` | Reject prefix `/0` with `Invalid prefix. Enter a number from 1 to 30`. | The expected invalid-prefix message was displayed. | Pass |
| T06 | R1 | `192.168.1.1/31` | Reject prefix `/31` with the invalid-prefix message. | The expected invalid-prefix message was displayed and the main menu returned. | Pass |
| T07 | R1 | `192.168.1.1/32` | Reject prefix `/32` with the invalid-prefix message. | The expected invalid-prefix message was displayed and the main menu returned. | Pass |
| T08 | R1 | `192.168.1.1/33` | Reject prefix `/33` with the invalid-prefix message. | The expected invalid-prefix message was displayed. | Pass |
| T09 | R1 | `192.168.1.1/30`; binary breakdown `n` | Network `192.168.1.0/30`; mask `255.255.255.252`; broadcast `192.168.1.3`; first/last host `192.168.1.1–192.168.1.2`; 4 total and 2 usable addresses. | The displayed subnet details matched the expected values. Completion message appeared. | Pass |

### R2 — Host Requirement

| ID | Req | Input | Expected result | Actual result | Result |
|---|---|---|---|---|---|
| T10 | R2 | `50` | Select `/26`, mask `255.255.255.192`, 64 total addresses, and 62 usable hosts. | `/26`, mask `255.255.255.192`, 64 total addresses, and 62 usable hosts were displayed. | Pass |
| T11 | R2 | `62` | Select `/26`, which provides exactly 62 usable hosts. | `/26`, 64 total addresses, and 62 usable hosts were displayed. | Pass |
| T12 | R2 | `63` | Select `/25`, because `/26` is insufficient. | `/25`, mask `255.255.255.128`, 128 total addresses, and 126 usable hosts were displayed. | Pass |
| T13 | R2 | `1` | Select `/30`, with 4 total addresses and 2 usable hosts. | `/30`, mask `255.255.255.252`, 4 total addresses, and 2 usable hosts were displayed. | Pass |
| T14 | R2 | `2` | Select `/30`, with 4 total addresses and 2 usable hosts. | `/30`, 4 total addresses, and 2 usable hosts were displayed. | Pass |
| T15 | R2 | `3` | Select `/29`, with 8 total addresses and 6 usable hosts. | `/29`, mask `255.255.255.248`, 8 total addresses, and 6 usable hosts were displayed. | Pass |
| T16 | R2 | `0` | Reject zero with `Number of hosts must be at least 1`. | The expected error message was displayed and the main menu returned. | Pass |
| T17 | R2 | `-5` | Reject a negative host count with `Number of hosts must be at least 1`. | The expected error message was displayed. | Pass |
| T18 | R2 | `abc` | Reject non-numeric input with `Please enter a number`. | The expected error message was displayed and the main menu returned. | Pass |
| T19 | R2 | `2147483646` | Select `/1`, mask `128.0.0.0`, 2,147,483,648 total addresses, and 2,147,483,646 usable hosts. | `/1`, mask `128.0.0.0`, 2,147,483,648 total addresses, and 2,147,483,646 usable hosts were displayed. | Pass |
| T20 | R2 | `2147483647` | Reject a host count above the supported maximum with `Number of hosts is too large`; do not crash. | The expected error message was displayed. | Pass |

### R3 — VLSM Allocator

| ID | Req | Input | Expected result | Actual result | Result |
|---|---|---|---|---|---|
| T21 | R3 | Parent `192.168.10.0/24`; hosts `100, 50, 20, 10` | Allocate non-overlapping subnets from largest to smallest: `192.168.10.0/25`, `192.168.10.128/26`, `192.168.10.192/27`, and `192.168.10.224/28`. Summary should show 240/256 addresses allocated (93.8%) and 16 free. | The allocation table showed the expected subnet, mask, usable range, and broadcast values for all four requirements. The shared test evidence also shows the Allocation Bar, legend, and Split Tree for this allocation. | Pass |
| T22 | R3 | Parent `192.168.10.0/30`; hosts `2, 2` | Reject allocation because the parent has insufficient address space; no partial allocation result. | `Not enough address space in the parent network` was displayed. | Pass |
| T23 | R3 | Parent `192.168.10.0/24`; empty host-requirement list | Reject empty input with `Input cannot be empty`. | `Input cannot be empty` was displayed. | Pass |
| T24 | R3 | Parent `192.168.10.0/24`; hosts `100, 0, 20` | Reject zero in the host list with `Host requirements must be positive numbers`. | The expected error message was displayed. | Pass |
| T25 | R3 | Parent `192.168.10.0/24`; hosts `100, abc, 20` | Reject non-numeric host-list elements with `Host requirements must be positive numbers`. | The expected error message was displayed. | Pass |
| T26 | R3 | Parent `192.168.10.0/24`; hosts `100,,20` | Reject an empty element in the comma-separated list with `Host requirements must be positive numbers`. | The expected error message was displayed. | Pass |
| T27 | R3 | Parent `192.168.10.999/24` | Reject invalid parent IPv4 address with `Invalid IPv4 address`. | The expected error message was displayed. | Pass |
| T28 | R3 | Parent `192.168.10.0/24`; hosts `2147483646` | Reject the allocation because the requested subnet cannot fit in the parent network. | `Not enough address space in the parent network` was displayed. | Pass |
| T29 | R3 | Parent `192.168.10.5/24`; hosts `100, 50, 20, 10` | Normalize the parent to `192.168.10.0/24` and produce the same four subnet allocations as T21. | The normalization message showed `192.168.10.5/24 → 192.168.10.0/24`. The four subnet allocations and summary (240/256 allocated; 93.8%; 16 free) matched the expected result. Allocation Bar, legend, and Split Tree were displayed. | Pass |
| T30 | R3 | Parent `192.168.10.0/10`; hosts `1028, 163884, 717384, 2` | Normalize parent to `192.128.0.0/10`. Allocate `/12`, `/14`, `/21`, and `/30` in descending host requirement order. Show 1,312,772 of 4,194,304 addresses allocated (31.3%), 2,881,532 free, all legend entries, and all allocated nodes in the Split Tree. Small segments may have zero visible bar cells but must be identified by a notice. | Parent normalized to `192.128.0.0/10`. Allocations were `717,384 → 192.128.0.0/12`, `163,884 → 192.144.0.0/14`, `1,028 → 192.148.0.0/21`, and `2 → 192.148.8.0/30`. Summary matched 1,312,772 allocated (31.3%) and 2,881,532 free. The notice identified the zero-cell small segments; the Split Tree showed all four allocations. | Pass |

### R4 — IP Membership Checker

| ID | Req | Input | Expected result | Actual result | Result |
|---|---|---|---|---|---|
| T31 | R4 | IP `192.168.1.37`; subnet `192.168.1.0/26` | Display `IP belongs to this subnet.` | The result table showed `192.168.1.37`, subnet `192.168.1.0/26`, and `IP belongs to this subnet.` | Pass |
| T32 | R4 | IP `192.168.1.70`; subnet `192.168.1.0/26` | Display `IP does not belong to this subnet.` | The result table showed `IP does not belong to this subnet.` | Pass |
| T33 | R4 | IP `192.168.1.0`; subnet `192.168.1.0/26` | Treat the network address as belonging to the subnet block. | The result table showed `IP belongs to this subnet.` | Pass |
| T34 | R4 | IP `192.168.1.63`; subnet `192.168.1.0/26` | Treat the broadcast address as belonging to the subnet block for membership checking. This does not mean it is a usable host. | The result showed `IP belongs to this subnet.` | Pass |
| T35 | R4 | IP `192.168.1.999` | Reject the address with `Invalid IPv4 address`; do not show a membership result. | The expected error message was displayed. | Pass |
| T36 | R4 | IP `192.168.1.37`; subnet `192.168.1.0/33` | Reject the prefix with `Invalid prefix. Enter a number from 1 to 30`. | The expected error message was displayed. | Pass |
| T37 | R4 | IP `192.168.1.37`; subnet `192.168.1.0` | Reject missing CIDR prefix with `Invalid subnet. Use the format 192.168.1.0/24`. | The expected error message was displayed. | Pass |

### UI and System Checks

| ID | Req | Input | Expected result | Actual result | Result |
|---|---|---|---|---|---|
| T38 | UI | `9` at the main menu | Display `Invalid menu option. Please select 0 to 4`; return to the menu without crashing. | The error message appeared in the supplied screenshot. Matthew's cross-testing notes record that the main menu was shown again. | Pass |
| T39 | UI | `abc` at the main menu | Display `Invalid menu option. Please select 0 to 4`; return to the menu. | The expected error message was displayed and the menu returned. | Pass |
| T40 | R1 / UI | `192.168.1.37/26`; binary breakdown `y` | Show Address, Subnet Mask, and Network binary rows; identify network bits in blue and host bits in yellow; show prefix `/26`, 26 network bits, and 6 host bits. | The binary rows and legend appeared. The output showed prefix `/26`, 26 network bits, and 6 host bits. | Pass |
| T41 | R1 / UI | `192.168.1.37/26`; binary breakdown `n` | Skip the binary breakdown and return to the main menu. | The binary breakdown was skipped and the application returned to the main menu. | Pass |
| T42 | UI | Enter `maybe` at the binary prompt, then `n` | Show the yes/no validation message, prompt again, then skip the breakdown after `n`. | The expected validation message appeared; after `n`, the breakdown was skipped and the menu appeared. | Pass |
| T43 | UI | Press Enter at the binary prompt | Use the default No option, skip the breakdown, and return to the main menu. | The breakdown was skipped and the main menu appeared. | Pass |
| T44 | UI | `0` at the main menu | Display `Goodbye!` and stop without a traceback. | `Goodbye!` appeared and the application returned to the shell without a traceback. | Pass |

### Integration and End-to-End Test

| ID | Req | Input / sequence | Expected result | Actual result | Result |
|---|---|---|---|---|---|
| T45 | R1–R4 | In one application session: R1 `192.168.1.37/26` (binary `n`); R2 `50`; R3 parent `192.168.10.0/24`, hosts `100, 50, 20, 10`; R4 IP `192.168.1.37`, subnet `192.168.1.0/26`; then exit with `0`. | All four features should produce their expected results, return to the main menu after each feature, retain no unwanted input/state from previous features, and exit with `Goodbye!`. | The shared workbook records a complete sequence through R1, R2, R3, and R4. Each feature displayed the expected results and returned to the menu; selecting `0` displayed `Goodbye!`. | Pass |

**T45 note:** Matthew's separate note records that his first attempt skipped a step and was not a valid end-to-end run. The shared workbook subsequently records a complete R1–R4 session ending with `Goodbye!`; this later complete run is the basis for the T45 Pass result above.

## Additional Verification (Fresh Clone)

These checks verify that the corrected project can be obtained from the shared GitHub repository, its module can be imported using the tracked filename, and its dependencies can be installed in a new environment. They are additional setup/repository checks and are not included in the 45 functional/UI/system/integration test cases.

| ID | Verification | Expected result | Actual result | Result |
|---|---|---|---|---|
| AV1 | Clone the repository, confirm Git tracks `src/vlsm.py` (not `src/VLSM.py`), import the VLSM module, and start `src/main.py`. | The clean clone contains exactly the lowercase module path; `import vlsm` succeeds; the application displays the main menu and exits normally with `Goodbye!`. | The clean clone listed `src/vlsm.py`. The module import smoke test succeeded (the console printed `B01 IMPORT: PASS`). Running `src/main.py` displayed the VLSMCLI banner and main menu; selecting `0` displayed `Goodbye!` without a traceback. | Pass |
| AV2 | Create a new virtual environment in the clean clone and install dependencies using `python -m pip install -r requirements.txt`; verify Rich and start the application with that environment's interpreter. | Dependency installation completes successfully; Rich is available in the new environment; the application starts and exits normally. | Installation from the cloned root-level `requirements.txt` succeeded. Installed packages included `rich 15.0.0`, `markdown-it-py 4.3.0`, `pygments 2.21.0`, and `mdurl 0.1.2`. `pip show rich` confirmed Rich was installed inside the clean clone's `.venv`. Running `src/main.py` with that environment displayed the main menu; selecting `0` displayed `Goodbye!`. | Pass |

### Clean-clone verification details

- Repository: `https://github.com/2627-Gasal-KPPL/kpplb_group12_calculatorVLSM`
- Branch: `main`
- Tested commit: `5b50bfa`
- Temporary clone: `%TEMP%\FP_KPPL_CLEAN_TEST_20261213_213028`
- The clean clone's `git status --short` produced no output, indicating no uncommitted changes in the clone after testing.

## Run 2 / Retesting

No functional test case (T01–T45) was recorded as failed in Run 1; therefore, no functional Run 2 retest was required. The two setup/repository issues found during cross-testing were corrected and successfully verified in a clean clone as AV1 and AV2 above. The first incomplete attempt at Matthew's T45 session was not counted as a pass; the later complete R1–R4 session recorded in the shared workbook is the evidence used for T45.

## Summary

- **45 functional/UI/system/integration test cases** were covered in Run 1.
- **Run 1: 45 Pass, 0 Fail** for T01–T45, based on the supplied testing workbook, cross-testing notes, and T38 evidence.
- R1 — Subnet Calculator: 9 test cases.
- R2 — Host Requirement: 11 test cases.
- R3 — VLSM Allocator: 10 test cases.
- R4 — IP Membership Checker: 7 test cases.
- UI / System checks: 7 test cases.
- Integration / End-to-End: 1 test case.
- No functional Run 2 was necessary because no functional test case was recorded as failed in Run 1.
- **AV1: Pass** — the lowercase VLSM module path was present in the clean clone, the module import succeeded, and the application started and exited normally.
- **AV2: Pass** — dependencies were installed from the committed root-level `requirements.txt` in a fresh virtual environment, and the application started and exited normally using that environment.
- Commit `5b50bfa` was pushed to the GitHub `main` branch before the clean clone was created. Both additional verifications were performed against that commit from the remote. The clean clone had no uncommitted changes after testing.

The functional test results and the two additional setup/repository verifications are reported separately. All recorded checks in this document passed; no pending setup/repository verification remains for commit `5b50bfa`.
