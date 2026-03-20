# 2024101035

This folder contains the assignment deliverables in the structure requested by the assignment brief.

## Repository Link

`https://github.com/sharif-commits/DASS-A2.git`

## Current Status

- `whitebox/` contains the completed Phase 1 diagram and white-box tests.
- `integration/` is the scaffold for the integration phase deliverables.
- `blackbox/` is the scaffold for the black-box phase deliverables.

## How To Run The White-Box Code

The white-box snapshot of the MoneyPoly source is in:

`whitebox/tests/moneypoly_project`

Run the program from inside `2024101035` with:

```powershell
cd whitebox\tests\moneypoly_project
python main.py
```

## How To Run The White-Box Tests

From inside `2024101035`:

```powershell
python -m pytest whitebox\tests -q
```

## How To Run Pylint

From inside `2024101035`:

```powershell
cd whitebox\tests\moneypoly_project
python -m pylint moneypoly --disable=missing-docstring,invalid-name,line-too-long,too-many-instance-attributes,too-many-arguments,too-many-positional-arguments,mixed-line-endings
```

## Required Final Files Still To Be Added

The assignment brief also requires these final report files:

- `whitebox/report.pdf`
- `integration/report.pdf`
- `blackbox/report.pdf`

The scaffold folders already exist, but the real PDF reports still need to be prepared and added.
