import streamlit as st
from monty_hall import simulate_monty_hall
from coin_sequence import simulate_coin_sequence
from ev_dice import simulate_ev_dice

st.set_page_config(page_title="OddsLab", page_icon="🎲", layout="centered")

st.title("OddsLab: Probability Simulator")
st.write("Interactive Monte Carlo simulations of classic quantitative interview puzzles.")

# Sidebar navigation
game = st.sidebar.radio(
    "Choose a simulation:",
    ["Monty Hall Paradox", "Coin-Flip Sequence Race", "EV Dice Game"]
)

# ---------------------------------------------------------
# GAME 1: MONTY HALL PARADOX
# ---------------------------------------------------------
if game == "Monty Hall Paradox":
    st.header("The Monty Hall Paradox")
    st.write(
        "You pick 1 of 3 doors. The host reveals a goat behind another door "
        "and asks if you want to stay or switch. Theory: **33.33% stay** vs. **66.67% switch**."
    )

    num_trials = st.slider("Number of simulations", min_value=100, max_value=50000, value=10000, step=100)

    if st.button("Run Simulation"):
        stay_rate, switch_rate = simulate_monty_hall(num_trials)
        col1, col2 = st.columns(2)
        col1.metric("Stay Win Rate", f"{stay_rate:.2f}%", delta=f"{stay_rate - 33.33:.2f}% vs theory")
        col2.metric("Switch Win Rate", f"{switch_rate:.2f}%", delta=f"{switch_rate - 66.67:.2f}% vs theory")

# ---------------------------------------------------------
# GAME 2: COIN-FLIP SEQUENCE RACE
# ---------------------------------------------------------
elif game == "Coin-Flip Sequence Race":
    st.header("Coin-Flip Sequence Race (HT vs. HH)")
    st.write(
        "How many flips does it take, on average, to hit a 2-flip pattern? "
        "Theory: **HT takes 4.0 flips**, while **HH takes 6.0 flips**."
    )

    target = st.selectbox("Select target sequence:", ["HT", "HH"])
    num_trials = st.slider("Number of simulations", min_value=100, max_value=50000, value=10000, step=100)

    if st.button("Run Simulation"):
        avg_flips = simulate_coin_sequence(target, num_trials)
        theoretical = 4.0 if target == "HT" else 6.0
        st.metric(
            f"Average Flips to Hit '{target}'",
            f"{avg_flips:.2f}",
            delta=f"{avg_flips - theoretical:.2f} vs theory ({theoretical:.1f})"
        )

# ---------------------------------------------------------
# GAME 3: EXPECTED VALUE DICE GAME
# ---------------------------------------------------------
elif game == "EV Dice Game":
    st.header("Expected Value (EV) Dice Game")
    st.write(
        "Roll a 6-sided die and get paid the face value. You may re-roll **once**. "
        "Theory: optimal stopping threshold is **4**, giving an EV of **$4.25**."
    )

    threshold = st.slider("Stopping threshold (keep if roll ≥ threshold)", min_value=1, max_value=6, value=4)
    num_trials = st.slider("Number of simulations", min_value=100, max_value=50000, value=25000, step=100)

    if st.button("Run Simulation"):
        avg_payout = simulate_ev_dice(threshold, num_trials)
        st.metric(
            f"Average Payout (Threshold = {threshold})",
            f"${avg_payout:.2f}",
            delta=f"${avg_payout - 4.25:.2f} vs optimal ($4.25)"
        )