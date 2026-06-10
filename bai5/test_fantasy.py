from main import calc_actual_withdrawal
import pytest


def test_withdraw_100_tokens():

    assert calc_actual_withdrawal(100) == 90.0


def test_negative_withdraw():

    with pytest.raises(ValueError):
        calc_actual_withdrawal(-100)