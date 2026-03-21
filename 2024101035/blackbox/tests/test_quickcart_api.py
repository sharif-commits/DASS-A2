"""Black-box API tests for QuickCart."""

from decimal import Decimal
import time

import pytest
import requests


def test_missing_roll_number_header_returns_401(base_url):
    response = requests.get(f"{base_url}/admin/users", timeout=10)

    assert response.status_code == 401
    assert response.json()["error"] == "Missing X-Roll-Number header"


def test_invalid_roll_number_header_returns_400(base_url):
    response = requests.get(
        f"{base_url}/admin/users",
        headers={"X-Roll-Number": "abc"},
        timeout=10,
    )

    assert response.status_code == 400
    assert "valid integer" in response.json()["error"]


def test_missing_user_header_returns_400(base_url, admin_headers):
    response = requests.get(f"{base_url}/profile", headers=admin_headers, timeout=10)

    assert response.status_code == 400
    assert response.json()["error"] == "Missing X-User-ID header"


def test_invalid_user_header_returns_400(base_url, admin_headers):
    headers = dict(admin_headers)
    headers["X-User-ID"] = "oops"
    response = requests.get(f"{base_url}/profile", headers=headers, timeout=10)

    assert response.status_code == 400
    assert "positive integer" in response.json()["error"]


def test_admin_users_returns_json_list_with_expected_keys(base_url, admin_headers):
    response = requests.get(f"{base_url}/admin/users", headers=admin_headers, timeout=10)

    assert response.status_code == 200
    payload = response.json()
    assert isinstance(payload, list)
    assert payload
    assert {"user_id", "name", "email", "phone", "wallet_balance", "loyalty_points"} <= set(
        payload[0]
    )


def test_profile_returns_expected_structure(base_url, user_headers):
    response = requests.get(f"{base_url}/profile", headers=user_headers, timeout=10)

    assert response.status_code == 200
    payload = response.json()
    assert {"user_id", "name", "email", "phone", "wallet_balance", "loyalty_points"} <= set(
        payload
    )


def test_profile_update_rejects_invalid_phone(base_url, user_headers):
    response = requests.put(
        f"{base_url}/profile",
        headers=user_headers,
        json={"name": "Frank Patel", "phone": "123"},
        timeout=10,
    )

    assert response.status_code == 400
    assert "10 digits" in response.json()["error"]


def test_product_lookup_missing_id_returns_404(base_url, user_headers):
    response = requests.get(
        f"{base_url}/products/999999", headers=user_headers, timeout=10
    )

    assert response.status_code == 404
    assert response.json()["error"] == "Product not found"


def test_products_list_contains_only_active_products(base_url, user_headers):
    response = requests.get(f"{base_url}/products", headers=user_headers, timeout=10)

    assert response.status_code == 200
    payload = response.json()
    assert isinstance(payload, list)
    assert payload
    assert all(item["is_active"] is True for item in payload)


@pytest.mark.xfail(reason="BUG-BB-01: product sorting does not return ascending price order")
def test_products_sort_asc_returns_ascending_prices(base_url, user_headers):
    response = requests.get(
        f"{base_url}/products?sort=asc", headers=user_headers, timeout=10
    )

    assert response.status_code == 200
    prices = [item["price"] for item in response.json()]
    assert prices == sorted(prices)


@pytest.mark.xfail(reason="BUG-BB-02: valid address creation rejects all tested 6-digit pincodes")
def test_add_address_accepts_valid_six_digit_pincode(base_url, user_headers):
    response = requests.post(
        f"{base_url}/addresses",
        headers=user_headers,
        json={
            "label": "HOME",
            "street": "12345 Test Street",
            "city": "Delhi",
            "pincode": "110011",
            "is_default": True,
        },
        timeout=10,
    )

    assert response.status_code == 200
    payload = response.json()
    assert "address" in payload
    assert payload["address"]["pincode"] == "110011"


def test_delete_missing_address_returns_404(base_url, user_headers):
    response = requests.delete(
        f"{base_url}/addresses/999999", headers=user_headers, timeout=10
    )

    assert response.status_code == 404
    assert response.json()["error"] == "Address not found"


@pytest.mark.xfail(reason="BUG-BB-03: cart add accepts quantity 0 instead of rejecting it")
def test_cart_add_rejects_zero_quantity(base_url, user_headers):
    response = requests.post(
        f"{base_url}/cart/add",
        headers=user_headers,
        json={"product_id": 1, "quantity": 0},
        timeout=10,
    )

    assert response.status_code == 400


def test_cart_add_missing_product_returns_404(base_url, user_headers):
    response = requests.post(
        f"{base_url}/cart/add",
        headers=user_headers,
        json={"product_id": 999999, "quantity": 1},
        timeout=10,
    )

    assert response.status_code == 404
    assert response.json()["error"] == "Product not found"


@pytest.mark.xfail(reason="BUG-BB-04: cart subtotal and total calculations are incorrect")
def test_cart_subtotal_and_total_are_calculated_correctly(base_url, user_headers):
    requests.post(
        f"{base_url}/cart/add",
        headers=user_headers,
        json={"product_id": 1, "quantity": 2},
        timeout=10,
    )
    response = requests.get(f"{base_url}/cart", headers=user_headers, timeout=10)

    assert response.status_code == 200
    payload = response.json()
    assert payload["items"][0]["subtotal"] == 240
    assert payload["total"] == 240


def test_cart_update_rejects_zero_quantity(base_url, user_headers):
    requests.post(
        f"{base_url}/cart/add",
        headers=user_headers,
        json={"product_id": 1, "quantity": 1},
        timeout=10,
    )
    response = requests.post(
        f"{base_url}/cart/update",
        headers=user_headers,
        json={"product_id": 1, "quantity": 0},
        timeout=10,
    )

    assert response.status_code == 400
    assert ">= 1" in response.json()["error"]


def test_cart_remove_missing_item_returns_404(base_url, user_headers):
    response = requests.post(
        f"{base_url}/cart/remove",
        headers=user_headers,
        json={"product_id": 1},
        timeout=10,
    )

    assert response.status_code == 404


def test_apply_expired_coupon_returns_400(base_url, user_headers):
    requests.post(
        f"{base_url}/cart/add",
        headers=user_headers,
        json={"product_id": 1, "quantity": 2},
        timeout=10,
    )
    response = requests.post(
        f"{base_url}/coupon/apply",
        headers=user_headers,
        json={"coupon_code": "BIGDEAL500"},
        timeout=10,
    )

    assert response.status_code == 400
    assert response.json()["error"] == "Coupon expired"


def test_checkout_rejects_invalid_payment_method(base_url, user_headers):
    response = requests.post(
        f"{base_url}/checkout",
        headers=user_headers,
        json={"payment_method": "UPI"},
        timeout=10,
    )

    assert response.status_code == 400
    assert response.json()["error"] == "Invalid payment method"


@pytest.mark.xfail(reason="BUG-BB-06: wallet balance shows floating precision error after payment")
def test_wallet_pay_deducts_exact_amount(base_url, user_headers):
    before = requests.get(f"{base_url}/wallet", headers=user_headers, timeout=10).json()[
        "wallet_balance"
    ]
    requests.post(
        f"{base_url}/wallet/add",
        headers=user_headers,
        json={"amount": 100},
        timeout=10,
    )
    response = requests.post(
        f"{base_url}/wallet/pay",
        headers=user_headers,
        json={"amount": 50},
        timeout=10,
    )

    assert response.status_code == 200
    expected_balance = Decimal(str(before)) + Decimal("50")
    assert Decimal(str(response.json()["wallet_balance"])) == expected_balance


def test_loyalty_redeem_reduces_points(base_url, user_headers):
    before = requests.get(f"{base_url}/loyalty", headers=user_headers, timeout=10).json()[
        "loyalty_points"
    ]
    response = requests.post(
        f"{base_url}/loyalty/redeem",
        headers=user_headers,
        json={"points": 10},
        timeout=10,
    )

    assert response.status_code == 200
    assert response.json()["loyalty_points"] == before - 10


@pytest.mark.xfail(reason="BUG-BB-07: review endpoint accepts rating above 5")
def test_reviews_reject_rating_above_five(base_url, user_headers):
    response = requests.post(
        f"{base_url}/products/1/reviews",
        headers=user_headers,
        json={"rating": 6, "comment": "bad"},
        timeout=10,
    )

    assert response.status_code == 400


def test_reviews_reject_empty_comment(base_url, user_headers):
    response = requests.post(
        f"{base_url}/products/1/reviews",
        headers=user_headers,
        json={"rating": 5, "comment": ""},
        timeout=10,
    )

    assert response.status_code == 400
    assert "between 1 and 200 characters" in response.json()["error"]


def test_support_ticket_create_and_status_transitions(base_url, user_headers):
    subject = f"Phase3 Ticket {int(time.time())}"
    create_response = requests.post(
        f"{base_url}/support/ticket",
        headers=user_headers,
        json={"subject": subject, "message": "Checking ticket creation flow"},
        timeout=10,
    )

    assert create_response.status_code == 200
    created = create_response.json()
    assert created["status"] == "OPEN"
    ticket_id = created["ticket_id"]

    bad_transition = requests.put(
        f"{base_url}/support/tickets/{ticket_id}",
        headers=user_headers,
        json={"status": "CLOSED"},
        timeout=10,
    )
    assert bad_transition.status_code == 400

    in_progress = requests.put(
        f"{base_url}/support/tickets/{ticket_id}",
        headers=user_headers,
        json={"status": "IN_PROGRESS"},
        timeout=10,
    )
    assert in_progress.status_code == 200
    assert in_progress.json()["status"] == "IN_PROGRESS"

    closed = requests.put(
        f"{base_url}/support/tickets/{ticket_id}",
        headers=user_headers,
        json={"status": "CLOSED"},
        timeout=10,
    )
    assert closed.status_code == 200
    assert closed.json()["status"] == "CLOSED"
