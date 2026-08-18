import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from black_scholes import BlackScholes


def test_call_put_parity():
    """Put-call paritet: C - P = S - K * e^(-r*t)"""
    bs = BlackScholes(
        time_to_maturity=1,
        strike=100,
        current_price=100,
        volatility=0.2,
        interest_rate=0.05,
    )
    bs.run()
    lhs = bs.call_price - bs.put_price
    rhs = bs.current_price - bs.strike * math.exp(-bs.interest_rate * bs.time_to_maturity)
    assert math.isclose(lhs, rhs, rel_tol=1e-9)


def test_known_values():
    """Sammenlignet mot en referanseverdi regnet ut med standard BS-formel."""
    bs = BlackScholes(
        time_to_maturity=2,
        strike=90,
        current_price=100,
        volatility=0.2,
        interest_rate=0.05,
    )
    bs.run()
    assert round(bs.call_price, 2) == 22.03
    assert round(bs.put_price, 2) == 3.47


def test_deep_in_the_money_call_price_close_to_intrinsic():
    """En dyp in-the-money call med lite tid igjen bør nærme seg indre verdi."""
    bs = BlackScholes(
        time_to_maturity=0.01,
        strike=50,
        current_price=150,
        volatility=0.2,
        interest_rate=0.05,
    )
    bs.run()
    intrinsic_value = bs.current_price - bs.strike
    assert abs(bs.call_price - intrinsic_value) < 1.0


def test_delta_bounds():
    """Delta for call skal ligge mellom 0 og 1."""
    bs = BlackScholes(
        time_to_maturity=1,
        strike=100,
        current_price=100,
        volatility=0.25,
        interest_rate=0.05,
    )
    bs.run()
    assert 0 <= bs.call_delta <= 1
    assert -1 <= bs.put_delta <= 0


def test_gamma_positive():
    """Gamma skal alltid være positiv, både for call og put."""
    bs = BlackScholes(
        time_to_maturity=1,
        strike=100,
        current_price=100,
        volatility=0.25,
        interest_rate=0.05,
    )
    bs.run()
    assert bs.call_gamma > 0
    assert bs.put_gamma > 0
