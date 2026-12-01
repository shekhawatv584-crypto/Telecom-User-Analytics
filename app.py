
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="TellCo User Analytics",
    page_icon="📊",
    layout="wide"
)

st.title("📊 TellCo Telecom User Analytics")
st.subheader("Customer Engagement, Experience & Satisfaction")

# Load Data
feature_df = pd.read_csv("telecom_feature_store.csv")
satisfaction_df = pd.read_csv("customer_satisfaction.csv")

# Merge Data
df = feature_df.merge(
    satisfaction_df,
    on="MSISDN/Number",
    how="left"
)


# KPI Metrics
col1, col2, col3 = st.columns(3)

kpis = [
    ("Total Customers", f"{df.shape[0]:,}"),
    ("Total Sessions", f"{df['Session_Count'].sum():,}"),
    ("Average Satisfaction", f"{df['Satisfaction_Score'].mean():.3f}")
]

for col, (title, value) in zip([col1, col2, col3], kpis):
    with col:
        st.markdown(
            f"""
            <div style="background:#263746;padding:22px;
            border-radius:12px;text-align:center;
            border-bottom:4px solid #2ECC71;">
                <h4 style="color:white;">{title}</h4>
                <h2 style="color:#2ECC71;">{value}</h2>
            </div>
            """,
            unsafe_allow_html=True
        )

st.divider()

# Engagement Analysis
st.header("Customer Engagement")

engagement_counts = df["Engagement_Cluster"].value_counts()

fig, ax = plt.subplots()
engagement_counts.plot(
    kind="bar",
    ax=ax,
    color=["#3498DB", "#2ECC71", "#F39C12"]
)
ax.set_xlabel("Engagement Cluster")
ax.set_ylabel("Customers")
st.pyplot(fig)

# Satisfaction Analysis
st.header("Customer Satisfaction")

fig, ax = plt.subplots()
ax.hist(
    df["Satisfaction_Score"].dropna(),
    bins=30,
    color="#8E44AD",
    edgecolor="white"
)
ax.set_xlabel("Satisfaction Score")
ax.set_ylabel("Number of Customers")
st.pyplot(fig)

# Customer Data
st.header("Customer Data")
st.dataframe(df.head(100), use_container_width=True)

st.success("Dashboard Loaded Successfully!")
