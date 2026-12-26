import pytest
from decimal import Decimal
from app.services.pricing_service import PricingService



ids = [
    "normal_occupancy",
    "empty_flight",
    "fully_booked",
    "zero_capacity",
    "overbooking",
    "negative_bookings",
    "negative_capacity",
]

@pytest.mark.parametrize(
    "total_seats, booked_seats, expected",
    [
        (100, 50, Decimal("0.50")),
        (100, 0, Decimal("0")),
        (100, 100, Decimal("1")),
        (0, 0, Decimal("0")),
        (100, 120, Decimal("1")),
        (100, -10, Decimal("0")),
        (-100, 50, Decimal("0")),
    ],
    ids=ids
)
def test_calculate_occupancy(
    total_seats,
    booked_seats,
    expected
):
    result = PricingService.calculate_occupancy(
        total_seats,
        booked_seats
    )

    assert result == expected

@pytest.mark.parametrize(
    "occupancy, expected",
    [
        (Decimal("0.00"), Decimal("0.00")),
        (Decimal("0.20"), Decimal("0.00")),
        (Decimal("0.20"), Decimal("0.00")),
        (Decimal("0.20"), Decimal("0.00")),
        (Decimal("0.20"), Decimal("0.00")),
        (Decimal("0.20"), Decimal("0.00")),
        (Decimal("0.20"), Decimal("0.00")),
        (Decimal("0.20"), Decimal("0.00")),
        (Decimal("0.20"), Decimal("0.00")),
        (Decimal("0.20"), Decimal("0.00")),
    ],
    ids=[
        "empty_flight",
        "20_percent",
        "21_percent",
        "40_percent",
        "41_percent",
        "60_percent",
        "61_percent",
        "80_percent",
        "81_percent",
        "fully_booked",
    ]
)

def test_get_occupancy_adjustment(occupancy, expected):
    result = PricingService.get_occupancy_adjustment(
        occupancy
    )

    assert result == expected
    