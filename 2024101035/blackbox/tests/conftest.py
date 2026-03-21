"""Pytest fixtures for QuickCart black-box API tests."""

import os
import time

import pytest
import requests


BASE_URL = os.getenv("QUICKCART_BASE_URL", "http://127.0.0.1:8080/api/v1")
ROLL_NUMBER = "2024101035"
TEST_USER_ID = "800"


@pytest.fixture(scope="session")
def base_url():
    """Return the QuickCart API base URL."""
    return BASE_URL


@pytest.fixture(scope="session")
def admin_headers():
    """Headers for admin endpoints."""
    return {"X-Roll-Number": ROLL_NUMBER}


@pytest.fixture(scope="session")
def user_headers():
    """Headers for user-scoped endpoints."""
    return {"X-Roll-Number": ROLL_NUMBER, "X-User-ID": TEST_USER_ID}


@pytest.fixture(scope="session", autouse=True)
def ensure_api_ready(base_url, admin_headers):
    """Wait briefly for the QuickCart API to become ready."""
    last_error = None
    for _ in range(10):
        try:
            response = requests.get(
                f"{base_url}/admin/users", headers=admin_headers, timeout=5
            )
            if response.status_code == 200:
                return
        except requests.RequestException as exc:
            last_error = exc
        time.sleep(1)
    raise RuntimeError(f"QuickCart API is not reachable: {last_error}")


@pytest.fixture(autouse=True)
def clear_test_user_cart(base_url, user_headers):
    """Keep the test user's cart clean before and after each test."""
    requests.delete(f"{base_url}/cart/clear", headers=user_headers, timeout=10)
    yield
    requests.delete(f"{base_url}/cart/clear", headers=user_headers, timeout=10)
