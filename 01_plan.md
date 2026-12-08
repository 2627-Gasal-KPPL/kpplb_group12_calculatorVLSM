# Project Plan: GradeCLI

## Problem and Users

Students often need to calculate course grades, semester GPA (IPS), and cumulative GPA (IPK) manually. This can be time-consuming and prone to errors, especially when assessment weights and course credits (SKS) differ.

GradeCLI is a simple command-line application for university students to calculate and estimate their academic grades quickly, accurately, and independently. It is intended for academic planning and not as a replacement for official university results.

## Planned Features

1. **Final Grade Calculator:** Calculate a weighted final score from assessment scores and percentage weights.
2. **Grade Converter:** Convert a numerical score into a letter grade and grade point using an agreed grading scale.
3. **Semester GPA Calculator (IPS):** Calculate the credit-weighted GPA of courses in one semester.
4. **Cumulative GPA Calculator (IPK):** Calculate the cumulative GPA using semester GPAs and their total credits, with estimates identified when rounded semester GPAs are entered.

The scope is limited to a text-based CLI with clear input validation and error messages. No GUI, database, login, or external API is planned. The team will confirm the grading scale and calculation rules during the requirements step.

## SDLC Method

**Waterfall.** The project has a small, clearly defined scope and a seven-day development period. Completing each SDLC step in order keeps the documentation, implementation, and testing consistent while reducing unnecessary rework.

## Members and Tasks

| Member | Tasks |
|--------|-------|
| Irsyad Akbar / 5025251243 | Requirements, CLI menu design, final grade calculator, grade converter, and testing Member 2's features. |
| Matthew Adrian Putra | Use case diagram and descriptions, data design, IPS and IPK calculators, and testing Member 1's features. |
| Both | Planning, document review, code integration, input validation, bug fixing, README, slides, and demo preparation. |

## Schedule

| Day / Date | Step | Output |
|------------|------|--------|
| 1 - Tue, Dec 8 | Plan and repository setup | `docs/01_plan.md`, initial repository structure |
| 2 - Wed, Dec 9 | Requirements, then use case | `docs/02_requirements.md`, `docs/03_use_case/use_case_diagram.png`, `docs/03_use_case/use_cases.md` |
| 3 - Thu, Dec 10 | Design | `docs/04_design.md` |
| 4-5 - Fri-Sat, Dec 11-12 | Code and integration | Working CLI in `src/`, draft `README.md` |
| 6 - Sun, Dec 13 | Test, fix bugs, and retest | `docs/05_testing.md`, actual test results |
| 7 - Mon, Dec 14 | Final review and demo rehearsal | Final `README.md`, `docs/slides.pdf`, complete repository |
| Tue, Dec 15 | Presentation (after development period) | Live demo, including invalid input handling, and Q&A |

Both members will commit and push completed work from their own GitHub accounts throughout the week to the repository provided by the evaluator. The project should be complete by Monday, December 14, 2026, with every requirement tested and both members ready to explain the full project on Tuesday, December 15, 2026.
