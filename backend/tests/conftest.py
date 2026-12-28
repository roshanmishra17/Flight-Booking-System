from datetime import datetime

import pytest


@pytest.fixture
def fixed_now():
    return datetime(2027, 1, 1, 12, 0, 0)