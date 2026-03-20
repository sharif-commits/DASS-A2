# Manual Verification Guide

Use this checklist before final submission.

## 1. Check Folder Structure

From the repo root, confirm the tracked GitHub-facing structure starts with:

```text
2024101035/
```

Inside it, confirm:

```text
2024101035/
  whitebox/
    code/
    diagrams/
    tests/
    report.pdf
  integration/
    diagrams/
    tests/
    code/
    report.pdf
  blackbox/
    tests/
    report.pdf
  README.md
```

## 2. Check Whitebox Diagram

Confirm this file exists and opens clearly:

- `2024101035/whitebox/diagrams/1.1_CFG.jpeg`

Verify manually:

- it is the CFG for `play_turn()`
- the decision branches are clear
- the major paths are represented

## 3. Run Whitebox Tests

From the repo root:

```powershell
cd 2024101035
python -m pytest whitebox\tests -q
```

Expected:

- `68 passed`

## 4. Run Pylint

From the repo root:

```powershell
cd 2024101035\whitebox\code
python -m pylint moneypoly --disable=missing-docstring,invalid-name,line-too-long,too-many-instance-attributes,too-many-arguments,too-many-positional-arguments,mixed-line-endings
```

Expected:

- final rating `10.00/10`

## 5. Check Commit History

From the repo root:

```powershell
git log --oneline --decorate --graph
```

Expected whitebox-related history:

- `Task 1.1: Control Flow Graph for play_turn()`
- `Iteration 1: ...`
- `Iteration 2: ...`
- `Iteration 3: ...`
- `Task 1.3: Add white-box test cases for Phase 1`
- `Error 1: ...`
- `Error 2: ...`
- `Error 3: ...`
- `Error 4: ...`

## 6. Export the Report

Before final submission:

- export `2024101035/whitebox/report.md` to `2024101035/whitebox/report.pdf`
- make sure the PDF includes the CFG image and the documented code/test changes

## 7. Check README

Open:

- `2024101035/README.md`

Confirm it includes:

- how to run the code
- how to run the tests
- the GitHub repository link

## 8. Final Zip

When ready:

1. confirm the required report files exist
2. zip only the `2024101035/` folder
3. name the zip:

```text
2024101035.zip
```
