# ============================================================
# AI REVENUE RECOVERY DASHBOARD
# ============================================================

import streamlit as st
import pandas as pd
import joblib
import os


# ============================================================
# 1. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="AI Revenue Recovery",
    page_icon="💰",
    layout="wide"
)


# ============================================================
# 2. LOAD MODEL AND DATA
# ============================================================

MODEL_PATH = r"C:\Users\DELL\ai_recovery_agent\recovery_model.pkl"
ENCODER_PATH = r"C:\Users\DELL\ai_recovery_agent\label_encoder.pkl"
DATA_PATH = r"C:\Users\DELL\ai_recovery_agent\transactions.csv"

@st.cache_resource
def load_model():

    model = joblib.load(MODEL_PATH)
    label_encoder = joblib.load(ENCODER_PATH)

    return model, label_encoder


@st.cache_data
def load_data():

    df = pd.read_csv(DATA_PATH)

    return df


model, label_encoder = load_model()
df = load_data()


# ============================================================
# 3. TITLE
# ============================================================

st.title("💰 AI Revenue Recovery Dashboard")

st.write(
    """
    An AI-powered system that predicts the probability of
    recovering failed payments and recommends the optimal
    retry strategy.
    """
)

st.divider()


# ============================================================
# 4. BUSINESS KPIs
# ============================================================

total_failed_payments = len(df)

total_transactions_amount = df["amount"].sum()

total_recovered_revenue = df["recovered_amount"].sum()

recovered_transactions = (
    df["recovery_success"] == 1
).sum()

recovery_rate = (
    recovered_transactions / total_failed_payments
) * 100

revenue_at_risk = (
    total_transactions_amount
    - total_recovered_revenue
)


# ============================================================
# KPI CARDS
# ============================================================

st.subheader("📊 Business Overview")

col1, col2, col3, col4, col5 = st.columns(5)


with col1:

    st.metric(
        "Failed Payments",
        f"{total_failed_payments:,}"
    )


with col2:

    st.metric(
        "Recovery Rate",
        f"{recovery_rate:.2f}%"
    )


with col3:

    st.metric(
        "Revenue Recovered",
        f"₹{total_recovered_revenue:,.0f}"
    )


with col4:

    st.metric(
        "Revenue at Risk",
        f"₹{revenue_at_risk:,.0f}"
    )


with col5:

    st.metric(
        "Avg Transaction",
        f"₹{df['amount'].mean():,.0f}"
    )


st.divider()


# ============================================================
# 5. PAYMENT RECOVERY PREDICTION
# ============================================================

st.subheader("🔍 Predict Payment Recovery")

st.write(
    "Enter the details of a failed payment to get an AI recommendation."
)


# ============================================================
# INPUT COLUMNS
# ============================================================

input_col1, input_col2 = st.columns(2)


with input_col1:

    amount = st.number_input(
        "Transaction Amount (₹)",
        min_value=100,
        max_value=500000,
        value=10000,
        step=100
    )


    failure_reason = st.selectbox(
        "Failure Reason",
        [
            "Insufficient Balance",
            "Bank Declined",
            "Network Error",
            "Authentication Failed",
            "Limit Exceeded",
            "Technical Error"
        ]
    )


    retry_count = st.number_input(
        "Retry Count",
        min_value=0,
        max_value=10,
        value=1
    )


with input_col2:

    previous_failures = st.number_input(
        "Previous Failures",
        min_value=0,
        max_value=20,
        value=0
    )


    customer_tenure_months = st.number_input(
        "Customer Tenure (Months)",
        min_value=1,
        max_value=120,
        value=24
    )


st.write("")


# ============================================================
# 6. PREDICTION BUTTON
# ============================================================

predict_button = st.button(
    "🔮 Predict Recovery",
    type="primary",
    use_container_width=True
)


# ============================================================
# 7. AI PREDICTION
# ============================================================

if predict_button:

    # --------------------------------------------------------
    # Encode failure reason
    # --------------------------------------------------------

    encoded_reason = label_encoder.transform(
        [failure_reason]
    )[0]


    # --------------------------------------------------------
    # Create input dataframe
    # --------------------------------------------------------

    input_data = pd.DataFrame({

        "amount": [amount],

        "failure_reason_encoded": [
            encoded_reason
        ],

        "retry_count": [
            retry_count
        ],

        "previous_failures": [
            previous_failures
        ],

        "customer_tenure_months": [
            customer_tenure_months
        ]

    })


    # --------------------------------------------------------
    # Predict probability
    # --------------------------------------------------------

    probability = model.predict_proba(
        input_data
    )[0][1]


    # --------------------------------------------------------
    # AI Decision
    # --------------------------------------------------------

    if probability >= 0.75:

        decision = "Retry Now"

        decision_type = "success"

        recommendation = (
            "High recovery probability. "
            "Retrying the payment now is recommended."
        )

    elif probability >= 0.50:

        decision = "Retry Later"

        decision_type = "warning"

        recommendation = (
            "Moderate recovery probability. "
            "Consider retrying the payment later."
        )

    else:

        decision = "Do Not Retry"

        decision_type = "error"

        recommendation = (
            "Low recovery probability. "
            "Avoid additional retry attempts."
        )


    # --------------------------------------------------------
    # Expected recovery
    # --------------------------------------------------------

    expected_recovery = (
        amount * probability
    )


    # --------------------------------------------------------
    # Display results
    # --------------------------------------------------------

    st.divider()

    st.subheader("🤖 AI Prediction")


    result1, result2, result3 = st.columns(3)


    with result1:

        st.metric(
            "Recovery Probability",
            f"{probability:.2%}"
        )


    with result2:

        st.metric(
            "AI Decision",
            decision
        )


    with result3:

        st.metric(
            "Expected Recovery",
            f"₹{expected_recovery:,.2f}"
        )


    # --------------------------------------------------------
    # Probability Progress Bar
    # --------------------------------------------------------

    st.write("### Recovery Probability")

    st.progress(
        float(probability)
    )


    # --------------------------------------------------------
    # Recommendation
    # --------------------------------------------------------

    st.write("### 💡 AI Recommendation")


    if decision_type == "success":

        st.success(recommendation)

    elif decision_type == "warning":

        st.warning(recommendation)

    else:

        st.error(recommendation)


st.divider()


# ============================================================
# 8. ANALYTICS
# ============================================================

st.subheader("📈 Recovery Analytics")


chart_col1, chart_col2 = st.columns(2)


# ============================================================
# 9. RECOVERY BY FAILURE REASON
# ============================================================

with chart_col1:

    st.write("### Recovery Rate by Failure Reason")


    recovery_by_reason = (
        df.groupby("failure_reason")[
            "recovery_success"
        ]
        .mean()
        .mul(100)
        .sort_values(
            ascending=False
        )
    )


    st.bar_chart(
        recovery_by_reason
    )


# ============================================================
# 10. RECOVERY BY RETRY COUNT
# ============================================================

with chart_col2:

    st.write("### Recovery Rate by Retry Count")


    recovery_by_retry = (
        df.groupby("retry_count")[
            "recovery_success"
        ]
        .mean()
        .mul(100)
    )


    st.line_chart(
        recovery_by_retry
    )


st.divider()


# ============================================================
# 11. REVENUE ANALYTICS
# ============================================================

st.subheader("💰 Revenue Analytics")


revenue_col1, revenue_col2 = st.columns(2)


with revenue_col1:

    st.write("### Recovered Revenue by Failure Reason")


    revenue_by_reason = (
        df.groupby("failure_reason")[
            "recovered_amount"
        ]
        .sum()
        .sort_values(
            ascending=False
        )
    )


    st.bar_chart(
        revenue_by_reason
    )


with revenue_col2:

    st.write("### Recovery Success Distribution")


    success_distribution = (
        df["recovery_success"]
        .value_counts()
        .rename(
            {
                0: "Not Recovered",
                1: "Recovered"
            }
        )
    )


    st.bar_chart(
        success_distribution
    )


st.divider()


# ============================================================
# 12. TRANSACTION DATA
# ============================================================

st.subheader("📋 Transaction History")


display_columns = [
    "transaction_id",
    "customer_id",
    "amount",
    "failure_reason",
    "retry_count",
    "previous_failures",
    "customer_tenure_months",
    "recovery_success",
    "recovered_amount"
]


st.dataframe(
    df[display_columns].head(100),
    use_container_width=True,
    height=400
)


# ============================================================
# 13. FOOTER
# ============================================================

st.divider()

st.caption(
    "AI Revenue Recovery System | "
    "Machine Learning Prototype using Synthetic Transaction Data"
)