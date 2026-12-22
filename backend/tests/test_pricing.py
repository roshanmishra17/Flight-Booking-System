from decimal import Decimal
from app.services.pricing_service import PricingService


def test_normal_occupancy():
    result = PricingService.calculate_occupancy(100, 50)
    assert result == Decimal("0.50")


def test_empty_flight():
    result = PricingService.calculate_occupancy(100, 0)
    assert result == Decimal("0")


def test_fully_booked_flight():
    result = PricingService.calculate_occupancy(100, 100)
    assert result == Decimal("1")

def test_zero_total_seats():
    result = PricingService.calculate_occupancy(0, 0)
    assert result == Decimal("0")


def test_overbooking():
    result = PricingService.calculate_occupancy(100, 120)
    assert result == Decimal("1")


def test_negative_booked_seats():
    result = PricingService.calculate_occupancy(100, -10)
    assert result == Decimal("0")


def test_negative_total_seats():
    result = PricingService.calculate_occupancy(-100, 50)
    assert result == Decimal("0")