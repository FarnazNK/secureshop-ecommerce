"""Regression coverage for the security and payment review."""

from decimal import Decimal

import pytest
from pydantic import ValidationError

from app.models.order import Order, OrderStatus
from app.schemas.auth import RegisterRequest
from app.services.payments import apply_refund


def test_stale_partial_refund_cannot_reduce_refunded_amount():
    order = Order(status=OrderStatus.PAID, total=Decimal("25.00"))
    order.amount_refunded = Decimal("10.00")
    apply_refund(order, {"amount_refunded": 500, "refunded": False})
    assert order.amount_refunded == Decimal("10.00")


def test_registration_rejects_oversized_utf8_password():
    with pytest.raises(ValidationError):
        RegisterRequest(
            email="review@example.com",
            password="Ab1" + "é" * 36,
            first_name="Test",
            last_name="User",
        )
