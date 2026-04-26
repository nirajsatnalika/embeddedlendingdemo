import streamlit as st
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression

# -----------------------------
# STEP 1: CREATE DUMMY DATA
# -----------------------------
np.random.seed(42)
n = 5000

data = pd.DataFrame({
    'income': np.random.randint(20000, 150000, n),
    'txn_count': np.random.randint(5, 100, n),
    'balance': np.random.randint(100, 20000, n),
    'avg_txn': np.random.randint(100, 5000, n),
})

# Target: 1 = approved, 0 = rejected (fake logic)
data['approved'] = (
    (data['income'] > 50000) &
    (data['txn_count'] > 20) &
    (data['balance'] > 2000)
).astype(int)

# -----------------------------
# STEP 2: TRAIN MODEL
# -----------------------------
X = data[['income', 'txn_count', 'balance', 'avg_txn']]
y = data['approved']

model = LogisticRegression()
model.fit(X, y)

# -----------------------------
# STEP 3: PREDICT FUNCTION
# -----------------------------
def predict_approval(income, txn, balance, avg_txn):
    prob = model.predict_proba([[income, txn, balance, avg_txn]])[0][1]
    return prob

# -----------------------------
# UI STARTS HERE
# -----------------------------
st.set_page_config(page_title="Embedded Lending Checkout", layout="centered")

st.title("🚗 QuickRide Checkout")

# Ride / Cart
st.markdown("### 🛍️ Your Ride")
st.write("Pickup: Airport → City Center")
purchase_value = st.number_input("Fare Amount (₹)", 1000, 50000, 1000)

st.divider()

# Profile Inputs
st.markdown("### 👤 Your Profile")
income = st.slider("Monthly Income", 20000, 150000, 60000)
txn = st.slider("Transactions", 5, 100, 30)
balance = st.slider("Wallet Balance", 100, 20000, 5000)
avg_txn = st.slider("Avg Transaction", 100, 5000, 1200)

st.divider()

# Payment
st.markdown("### 💳 Payment")
payment = st.radio("Choose method", ["UPI", "Card", "Wallet"])

if st.button("🚀 Confirm Ride"):

    import time
    st.warning("⚡ Checking eligibility...")
    time.sleep(1.5)

    prob = predict_approval(income, txn, balance, avg_txn)

    st.markdown(f"### 🤖 Approval Probability: {round(prob*100)}%")

    # -----------------------------
    # DECISION LOGIC
    # -----------------------------

    if prob < 0.4:
        st.error("❌ No offers available at this time")

        st.info("💡 Improve eligibility by:")
        st.write("- Increasing transaction activity")
        st.write("- Maintaining higher wallet balance")
        st.write("- Stable income patterns")

        st.warning("📞 You can connect with an agent for manual review")

    elif prob < 0.7:
        st.info("💳 Limited Offer Available")

        emi = purchase_value / 3
        st.write(f"Pay ₹{round(emi)} x 3 months")

        st.caption("Lower limit due to moderate eligibility")

    else:
        st.success("🎉 Pre-approved Offer!")

        emi = purchase_value / 6
        st.markdown(f"### 💰 ₹{round(emi)} / month for 6 months")

        st.success("✔ Instant approval • No paperwork")

        st.warning("⏳ Offer valid for 2 minutes")

        st.markdown("### 🤖 Why this offer?")
        st.write("✔ Strong transaction history")
        st.write("✔ Healthy wallet balance")
        st.write("✔ Stable income pattern")