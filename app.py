import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

from black_scholes import BlackScholes

st.set_page_config(
    page_title="Black-Scholes Pricing Model",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ----------------------------- SIDEBAR -----------------------------
with st.sidebar:
    st.title("📊 Black-Scholes Model")
    st.write("`Created by:`")
    linkedin_url = "https://www.linkedin.com/in/audunlongva"
    st.markdown(
        f'<a href="{linkedin_url}" target="_blank" style="text-decoration: none; color: inherit;">'
        f'<img src="https://cdn-icons-png.flaticon.com/512/174/174857.png" width="25" height="25" '
        f'style="vertical-align: middle; margin-right: 10px;">`Audun Longva`</a>',
        unsafe_allow_html=True,
    )

    st.divider()

    current_price = st.number_input("Current Asset Price", value=100.0)
    strike = st.number_input("Strike Price", value=100.0)
    time_to_maturity = st.number_input("Time to Maturity (Years)", value=1.0)
    volatility = st.number_input("Volatility (σ)", value=0.2)
    interest_rate = st.number_input("Risk-Free Interest Rate", value=0.05)

    st.divider()
    st.subheader("Heatmap parametre")
    spot_min = st.number_input("Min Spot Price", value=current_price * 0.8)
    spot_max = st.number_input("Max Spot Price", value=current_price * 1.2)
    vol_min = st.slider("Min Volatility for Heatmap", 0.01, 1.0, volatility * 0.5)
    vol_max = st.slider("Max Volatility for Heatmap", 0.01, 1.0, volatility * 1.5)

    spot_range = np.linspace(spot_min, spot_max, 10)
    vol_range = np.linspace(vol_min, vol_max, 10)


# ----------------------------- HOVEDINNHOLD -----------------------------
st.title("Black-Scholes Pricing Model")

bs = BlackScholes(
    time_to_maturity=time_to_maturity,
    strike=strike,
    current_price=current_price,
    volatility=volatility,
    interest_rate=interest_rate,
)
bs.run()

input_data = {
    "Current Asset Price": [current_price],
    "Strike Price": [strike],
    "Time to Maturity (Years)": [time_to_maturity],
    "Volatility (σ)": [volatility],
    "Risk-Free Interest Rate": [interest_rate],
}
st.table(input_data)

col1, col2 = st.columns(2)
with col1:
    st.markdown(
        f"""<div style="background-color:#90ee90; padding:20px; border-radius:10px; text-align:center;">
        <span style="font-size:22px;">CALL Value</span><br>
        <span style="font-size:30px; font-weight:bold;">${bs.call_price:.2f}</span>
        </div>""",
        unsafe_allow_html=True,
    )
with col2:
    st.markdown(
        f"""<div style="background-color:#ffb3b3; padding:20px; border-radius:10px; text-align:center;">
        <span style="font-size:22px;">PUT Value</span><br>
        <span style="font-size:30px; font-weight:bold;">${bs.put_price:.2f}</span>
        </div>""",
        unsafe_allow_html=True,
    )

# ----------------------------- GREKERE -----------------------------
st.divider()
st.subheader("Greeks")
g1, g2, g3, g4, g5 = st.columns(5)
g1.metric("Delta (Call)", f"{bs.call_delta:.4f}")
g2.metric("Gamma", f"{bs.call_gamma:.4f}")
g3.metric("Vega", f"{bs.call_vega:.4f}")
g4.metric("Theta (Call)", f"{bs.call_theta:.4f}")
g5.metric("Rho (Call)", f"{bs.call_rho:.4f}")

# ----------------------------- HEATMAP -----------------------------
st.divider()
st.title("Options Price - Interactive Heatmap")
st.info(
    "Explore how option prices fluctuate with varying 'Spot Prices and Volatility' "
    "levels using interactive heatmap parameters, while keeping 'Strike Price' constant."
)


def generate_heatmap_data(spot_range, vol_range, strike, time_to_maturity, interest_rate):
    call_prices = np.zeros((len(vol_range), len(spot_range)))
    put_prices = np.zeros((len(vol_range), len(spot_range)))

    for i, vol in enumerate(vol_range):
        for j, spot in enumerate(spot_range):
            temp_bs = BlackScholes(
                time_to_maturity=time_to_maturity,
                strike=strike,
                current_price=spot,
                volatility=vol,
                interest_rate=interest_rate,
            )
            temp_bs.run()
            call_prices[i, j] = temp_bs.call_price
            put_prices[i, j] = temp_bs.put_price

    return call_prices, put_prices


call_prices, put_prices = generate_heatmap_data(
    spot_range, vol_range, strike, time_to_maturity, interest_rate
)

col1, col2 = st.columns(2)

with col1:
    st.subheader("Call Price Heatmap")
    fig, ax = plt.subplots(figsize=(8, 6))
    sns.heatmap(
        call_prices,
        xticklabels=[f"{s:.2f}" for s in spot_range],
        yticklabels=[f"{v:.2f}" for v in vol_range],
        annot=True,
        fmt=".2f",
        cmap="viridis",
        ax=ax,
    )
    ax.set_xlabel("Spot Price")
    ax.set_ylabel("Volatility")
    st.pyplot(fig)

with col2:
    st.subheader("Put Price Heatmap")
    fig, ax = plt.subplots(figsize=(8, 6))
    sns.heatmap(
        put_prices,
        xticklabels=[f"{s:.2f}" for s in spot_range],
        yticklabels=[f"{v:.2f}" for v in vol_range],
        annot=True,
        fmt=".2f",
        cmap="viridis",
        ax=ax,
    )
    ax.set_xlabel("Spot Price")
    ax.set_ylabel("Volatility")
    st.pyplot(fig)
