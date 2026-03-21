# Blackbox Report

## Student Details

- Roll Number: `2024101035`
- Repository: `https://github.com/sharif-commits/DASS-A2.git`

## Overview

This report presents the Phase 3 black-box testing work completed for the QuickCart REST API. The tests were designed only from the API documentation and observed API behavior, without using the internal implementation.

The test suite uses:

- `pytest`
- `requests`

Final execution result:

- `18 passed`
- `6 xfailed` for confirmed API bugs

## Test Design Strategy

The test suite was designed to cover the categories required in the assignment:

- valid requests
- invalid inputs
- missing fields or headers
- wrong data types
- boundary values

The automated tests verify:

- HTTP status codes
- JSON response structures
- correctness of returned data against the API specification

## Test Cases

### 1. Missing `X-Roll-Number` header

- Endpoint: `GET /api/v1/admin/users`
- Input: no headers
- Expected output: `401`
- Actual result: `401`
- Justification: verifies the global authentication rule for all requests

### 2. Invalid `X-Roll-Number` header

- Endpoint: `GET /api/v1/admin/users`
- Input: `X-Roll-Number: abc`
- Expected output: `400`
- Actual result: `400`
- Justification: checks wrong data type handling in headers

### 3. Missing `X-User-ID` header

- Endpoint: `GET /api/v1/profile`
- Input: valid roll number, missing user header
- Expected output: `400`
- Actual result: `400`
- Justification: verifies user-scoped header validation

### 4. Invalid `X-User-ID` header

- Endpoint: `GET /api/v1/profile`
- Input: `X-User-ID: oops`
- Expected output: `400`
- Actual result: `400`
- Justification: checks wrong data type handling for the user header

### 5. Admin users endpoint structure

- Endpoint: `GET /api/v1/admin/users`
- Input: valid roll number
- Expected output: `200` and a JSON list of user objects
- Actual result: `200` with the expected keys
- Justification: confirms the admin inspection endpoint works and returns structured JSON

### 6. Profile endpoint structure

- Endpoint: `GET /api/v1/profile`
- Input: valid headers for user `800`
- Expected output: `200` and profile fields such as `user_id`, `name`, `email`, `phone`, `wallet_balance`, `loyalty_points`
- Actual result: `200` with the expected keys
- Justification: validates a basic user-scoped read endpoint

### 7. Profile update with invalid phone

- Endpoint: `PUT /api/v1/profile`
- Input: `phone=123`
- Expected output: `400`
- Actual result: `400`
- Justification: boundary and invalid-input validation for profile updates

### 8. Missing product lookup

- Endpoint: `GET /api/v1/products/999999`
- Input: non-existent product ID
- Expected output: `404`
- Actual result: `404`
- Justification: verifies not-found behavior

### 9. Products list contains only active items

- Endpoint: `GET /api/v1/products`
- Input: valid user headers
- Expected output: `200` and only active products
- Actual result: `200`; returned products were active
- Justification: checks list filtering against the API documentation

### 10. Product sorting by ascending price

- Endpoint: `GET /api/v1/products?sort=asc`
- Input: valid user headers
- Expected output: prices in ascending order
- Actual result: products were not sorted by ascending price
- Justification: verifies documented sorting behavior

### 11. Address creation with valid pincode

- Endpoint: `POST /api/v1/addresses`
- Input: valid label, street, city, six-digit pincode, and default flag
- Expected output: `200` with created address object
- Actual result: `400` with `Invalid pincode`
- Justification: checks valid input acceptance for address creation

### 12. Delete non-existent address

- Endpoint: `DELETE /api/v1/addresses/999999`
- Input: non-existent address ID
- Expected output: `404`
- Actual result: `404`
- Justification: validates not-found handling for address deletion

### 13. Cart add with zero quantity

- Endpoint: `POST /api/v1/cart/add`
- Input: `quantity=0`
- Expected output: `400`
- Actual result: request was accepted
- Justification: boundary check for cart quantity

### 14. Cart add with non-existent product

- Endpoint: `POST /api/v1/cart/add`
- Input: missing product ID
- Expected output: `404`
- Actual result: `404`
- Justification: validates missing-resource handling in cart operations

### 15. Cart subtotal and total calculation

- Endpoint: `GET /api/v1/cart`
- Input: add product `1` with quantity `2`, then fetch cart
- Expected output: subtotal `240`, total `240`
- Actual result: subtotal and total were incorrect
- Justification: checks one of the most important business calculations in the API

### 16. Cart update with zero quantity

- Endpoint: `POST /api/v1/cart/update`
- Input: `quantity=0`
- Expected output: `400`
- Actual result: `400`
- Justification: boundary-value validation for cart updates

### 17. Remove missing cart item

- Endpoint: `POST /api/v1/cart/remove`
- Input: remove a product that is not in the cart
- Expected output: `404`
- Actual result: `404`
- Justification: verifies correct missing-item behavior

### 18. Apply expired coupon

- Endpoint: `POST /api/v1/coupon/apply`
- Input: `coupon_code=BIGDEAL500`
- Expected output: `400`
- Actual result: `400`
- Justification: validates coupon expiry logic

### 19. Checkout with invalid payment method

- Endpoint: `POST /api/v1/checkout`
- Input: `payment_method=UPI`
- Expected output: `400`
- Actual result: `400`
- Justification: checks allowed payment-method validation

### 20. Wallet payment exact deduction

- Endpoint: `POST /api/v1/wallet/add` and `POST /api/v1/wallet/pay`
- Input: add `100`, then pay `50`
- Expected output: final wallet balance reduced by exactly `50`
- Actual result: floating precision error appeared in the returned balance
- Justification: verifies one of the explicitly required wallet rules in the specification

### 21. Review with rating above 5

- Endpoint: `POST /api/v1/products/1/reviews`
- Input: `rating=6`
- Expected output: `400`
- Actual result: request was accepted
- Justification: boundary validation for review ratings

### 22. Review with empty comment

- Endpoint: `POST /api/v1/products/1/reviews`
- Input: empty comment
- Expected output: `400`
- Actual result: `400`
- Justification: validates review comment length rules

### 23. Support ticket creation and valid transitions

- Endpoint: `POST /api/v1/support/ticket`, `PUT /api/v1/support/tickets/{ticket_id}`
- Input: create ticket, then move `OPEN -> IN_PROGRESS -> CLOSED`
- Expected output: valid status transitions succeed
- Actual result: all valid transitions succeeded
- Justification: verifies the main support-ticket workflow

### 24. Support ticket invalid transition

- Endpoint: `PUT /api/v1/support/tickets/{ticket_id}`
- Input: attempt `OPEN -> CLOSED`
- Expected output: `400`
- Actual result: `400`
- Justification: verifies status-transition rules

## Confirmed Bug Reports

### BUG-BB-01: Product sorting is not ascending

- Endpoint tested: `GET /api/v1/products?sort=asc`
- Request payload:
  - Method: `GET`
  - URL: `http://127.0.0.1:8080/api/v1/products?sort=asc`
  - Headers: `X-Roll-Number`, `X-User-ID`
  - Body: none
- Expected result: products sorted by price in ascending order
- Actual result: prices were not returned in ascending order

### BUG-BB-02: Valid address creation rejects valid six-digit pincodes

- Endpoint tested: `POST /api/v1/addresses`
- Request payload:
  - Method: `POST`
  - URL: `http://127.0.0.1:8080/api/v1/addresses`
  - Headers: `X-Roll-Number`, `X-User-ID`
  - Body:
    - `label=HOME`
    - `street=12345 Test Street`
    - `city=Delhi`
    - `pincode=110011`
    - `is_default=true`
- Expected result: address created successfully
- Actual result: `400` with `Invalid pincode`

### BUG-BB-03: Cart add accepts zero quantity

- Endpoint tested: `POST /api/v1/cart/add`
- Request payload:
  - Method: `POST`
  - URL: `http://127.0.0.1:8080/api/v1/cart/add`
  - Headers: `X-Roll-Number`, `X-User-ID`
  - Body:
    - `product_id=1`
    - `quantity=0`
- Expected result: `400`
- Actual result: request was accepted

### BUG-BB-04: Cart subtotal and total calculations are incorrect

- Endpoint tested: `GET /api/v1/cart`
- Request payload:
  - Method: `GET`
  - URL: `http://127.0.0.1:8080/api/v1/cart`
  - Headers: `X-Roll-Number`, `X-User-ID`
  - Body: none
- Expected result: subtotal should equal `quantity * unit_price`, and total should equal the sum of all subtotals
- Actual result: negative and incorrect subtotal and total values were returned

### BUG-BB-05: Wallet pay response does not preserve exact amount deduction

- Endpoint tested: `POST /api/v1/wallet/add`, `POST /api/v1/wallet/pay`
- Request payload:
  - Method: `POST`
  - URL: `http://127.0.0.1:8080/api/v1/wallet/pay`
  - Headers: `X-Roll-Number`, `X-User-ID`
  - Body:
    - `amount=50`
- Expected result: the response balance should show exact arithmetic after deduction
- Actual result: returned balance showed floating precision noise such as `168.39999999999998`

### BUG-BB-06: Review endpoint accepts rating above 5

- Endpoint tested: `POST /api/v1/products/1/reviews`
- Request payload:
  - Method: `POST`
  - URL: `http://127.0.0.1:8080/api/v1/products/1/reviews`
  - Headers: `X-Roll-Number`, `X-User-ID`
  - Body:
    - `rating=6`
    - `comment=bad`
- Expected result: `400`
- Actual result: review was created successfully

## Final Verification

The final black-box phase was verified with:

- `pytest`: `18 passed`
- documented API bugs: `6 xfailed`

## Conclusion

The QuickCart black-box phase now includes:

- a pytest-based API test suite
- valid, invalid, missing-header, wrong-type, and boundary-value test coverage
- JSON structure and status-code validation
- documented bug reports for confirmed mismatches between the API specification and actual behavior
