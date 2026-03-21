# Blackbox Manual Verification

Use this checklist before final submission for Phase 3.

## 1. Check Folder Structure

Confirm:

```text
2024101035/
  blackbox/
    tests/
    report.pdf
```

## 2. Start The QuickCart Server

From the repo root:

```powershell
docker load -i quickcart_image_x86.tar
docker run -d --rm --name quickcart_phase3 -p 8080:8080 quickcart
```

Expected:

- QuickCart runs on `http://127.0.0.1:8080`

## 3. Run The Blackbox Tests

From the repo root:

```powershell
cd 2024101035
python -m pytest blackbox\tests -q -rXx
```

Expected:

- `18 passed`
- `6 xfailed`

## 4. Check Bug Cases

The expected bug cases in the current API are:

- product sorting is not really ascending
- valid address creation rejects valid six-digit pincodes
- cart add accepts zero quantity
- cart subtotal and total calculations are incorrect
- wallet balance shows floating precision issues after payment
- review creation accepts rating above 5

## 5. Check Report

Before final submission:

- export `2024101035/blackbox/report.md` to `2024101035/blackbox/report.pdf`

## 6. Stop The Container After Testing

From the repo root:

```powershell
docker stop quickcart_phase3
```
