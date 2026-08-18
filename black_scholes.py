"""
Black-Scholes prisingsmodell for europeiske opsjoner.

Inneholder selve matematikken: call/put-pris og de vanligste grekerne
(Delta, Gamma, Vega, Theta, Rho). Denne modulen har ingen avhengighet
til Streamlit, så den kan testes og gjenbrukes helt uavhengig av UI-et.
"""

from numpy import exp, sqrt, log
from scipy.stats import norm


class BlackScholes:
    def __init__(
        self,
        time_to_maturity: float,
        strike: float,
        current_price: float,
        volatility: float,
        interest_rate: float,
    ):
        self.time_to_maturity = time_to_maturity
        self.strike = strike
        self.current_price = current_price
        self.volatility = volatility
        self.interest_rate = interest_rate

    def run(self):
        t = self.time_to_maturity
        k = self.strike
        s = self.current_price
        sigma = self.volatility
        r = self.interest_rate

        d1 = (
            log(s / k) + (r + 0.5 * sigma ** 2) * t
        ) / (sigma * sqrt(t))
        d2 = d1 - sigma * sqrt(t)

        call_price = s * norm.cdf(d1) - k * exp(-r * t) * norm.cdf(d2)
        put_price = k * exp(-r * t) * norm.cdf(-d2) - s * norm.cdf(-d1)

        self.call_price = call_price
        self.put_price = put_price

        # --- Greeks ---
        # Delta: endring i opsjonspris per enhet endring i spotpris
        self.call_delta = norm.cdf(d1)
        self.put_delta = self.call_delta - 1

        # Gamma: endring i delta per enhet endring i spotpris (lik for call/put)
        self.call_gamma = norm.pdf(d1) / (s * sigma * sqrt(t))
        self.put_gamma = self.call_gamma

        # Vega: endring i pris per enhet endring i volatilitet (delt på 100 for %-punkt)
        self.call_vega = s * norm.pdf(d1) * sqrt(t) / 100
        self.put_vega = self.call_vega

        # Theta: tidsforfall, per år -> delt på 365 for daglig verdi
        self.call_theta = (
            -(s * norm.pdf(d1) * sigma) / (2 * sqrt(t))
            - r * k * exp(-r * t) * norm.cdf(d2)
        ) / 365
        self.put_theta = (
            -(s * norm.pdf(d1) * sigma) / (2 * sqrt(t))
            + r * k * exp(-r * t) * norm.cdf(-d2)
        ) / 365

        # Rho: endring i pris per enhet endring i rente (delt på 100 for %-punkt)
        self.call_rho = k * t * exp(-r * t) * norm.cdf(d2) / 100
        self.put_rho = -k * t * exp(-r * t) * norm.cdf(-d2) / 100

        return call_price, put_price


if __name__ == "__main__":
    bs = BlackScholes(
        time_to_maturity=2,
        strike=90,
        current_price=100,
        volatility=0.2,
        interest_rate=0.05,
    )
    bs.run()
    print(f"Call price: {bs.call_price:.4f}")
    print(f"Put price:  {bs.put_price:.4f}")
