# Integration Manual Verification

Use this checklist before final submission for Phase 2.

## 1. Check Folder Structure

Confirm:

```text
2024101035/
  integration/
    diagrams/
    tests/
    code/
    report.pdf
```

## 2. Check Call Graph

Confirm this file exists after you draw it:

- `2024101035/integration/diagrams/2.1_call_graph.jpeg`

Verify manually:

- each node is a single function
- arrows show which function calls another
- cross-module calls are clearly visible

## 3. Run The Integration Code

From the repo root:

```powershell
cd 2024101035\integration\code
python main.py
```

Expected:

- the StreetRace Manager menu opens without import errors

## 4. Run The Integration Tests

From the repo root:

```powershell
cd 2024101035
python -m pytest integration\tests -q
```

Expected:

- `11 passed`

## 5. Optional Coverage Check

From the repo root:

```powershell
cd 2024101035
python -m pytest integration\tests -q --cov=integration/code/streetrace_manager
```

Expected:

- application coverage close to `88%`

## 6. Check Report

Before final submission:

- export `2024101035/integration/report.md` to `2024101035/integration/report.pdf`
- make sure the PDF includes the call-graph image

## 7. Check README

Open:

- `2024101035/README.md`

Confirm it includes:

- how to run the integration code
- how to run the integration tests
- the repository link
