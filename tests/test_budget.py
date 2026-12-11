import threading
import time

import pytest

from nightshift.budget import BudgetTimeout, InflightBudget


def test_reservations_wait_for_room(tmp_path):
    b = InflightBudget(tmp_path, limit=100, poll=0.01)
    order = []
    with b.reserve(80):
        assert b.in_flight() == 80

        def second():
            with b.reserve(50):
                order.append("second")

        t = threading.Thread(target=second)
        t.start()
        time.sleep(0.1)
        assert order == []
        order.append("first done")
    t.join(2)
    assert order == ["first done", "second"]
    assert b.in_flight() == 0


def test_alone_may_exceed_the_limit(tmp_path):
    b = InflightBudget(tmp_path, limit=10)
    with b.reserve(500):
        assert b.in_flight() == 500


def test_timeout(tmp_path):
    b = InflightBudget(tmp_path, limit=10, poll=0.01, max_wait=0.05)
    with b.reserve(8):
        with pytest.raises(BudgetTimeout):
            with b.reserve(5):
                pass


def test_request_slots(tmp_path):
    b = InflightBudget(tmp_path, limit=10_000, max_requests=2, poll=0.01, max_wait=0.05)
    with b.reserve(1), b.reserve(1):
        with pytest.raises(BudgetTimeout):
            with b.reserve(1):
                pass
