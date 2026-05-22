import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(
    page_title="Customer Churn Dashboard",
    layout="wide"
)

st.title("Customer Churn Prediction Dashboard")

st.write(
    "This dashboard analyzes telecom customer churn patterns and highlights "
    "business factors that may influence customer retention."
)

# Load data
df = pd.read_csv("data/WA_Fn-UseC_-Telco-Customer-Churn.csv.xls")

# Clean TotalCharges
df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
df["TotalCharges"] = df["TotalCharges"].fillna(df["TotalCharges"].median())

# Keep original churn labels for charts
df["Churn_Label"] = df["Churn"]

# Convert churn to numeric for metrics
df["Churn"] = df["Churn"].map({"Yes": 1, "No": 0})

st.subheader("Dataset Preview")
st.dataframe(df.head())

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Customers", len(df))

with col2:
    churn_rate = df["Churn"].mean() * 100
    st.metric("Churn Rate", f"{churn_rate:.2f}%")

with col3:
    avg_monthly_charge = df["MonthlyCharges"].mean()
    st.metric("Average Monthly Charge", f"${avg_monthly_charge:.2f}")

st.subheader("Churn Distribution")

fig1, ax1 = plt.subplots()
sns.countplot(x="Churn_Label", data=df, ax=ax1)
ax1.set_title("Customer Churn Distribution")
ax1.set_xlabel("Churn")
ax1.set_ylabel("Number of Customers")
st.pyplot(fig1)

st.subheader("Contract Type vs Churn")

fig2, ax2 = plt.subplots(figsize=(8, 4))
sns.countplot(x="Contract", hue="Churn_Label", data=df, ax=ax2)
ax2.set_title("Contract Type vs Churn")
ax2.set_xlabel("Contract Type")
ax2.set_ylabel("Number of Customers")
plt.xticks(rotation=15)
st.pyplot(fig2)

st.subheader("Tenure vs Churn")

fig3, ax3 = plt.subplots(figsize=(8, 4))
sns.boxplot(x="Churn_Label", y="tenure", data=df, ax=ax3)
ax3.set_title("Customer Tenure vs Churn")
ax3.set_xlabel("Churn")
ax3.set_ylabel("Tenure in Months")
st.pyplot(fig3)

st.subheader("Monthly Charges vs Churn")

fig4, ax4 = plt.subplots(figsize=(8, 4))
sns.boxplot(x="Churn_Label", y="MonthlyCharges", data=df, ax=ax4)
ax4.set_title("Monthly Charges vs Churn")
ax4.set_xlabel("Churn")
ax4.set_ylabel("Monthly Charges")
st.pyplot(fig4)

st.subheader("Business Insights")

st.write(
    """
    - Month-to-month customers show higher churn behavior.
    - Customers with shorter tenure are more likely to leave.
    - Higher monthly charges appear to be associated with churn risk.
    - Contract type and payment behavior can help identify at-risk customers.
    - The analysis can support retention strategies by helping the business target high-risk users earlier.
    """
)
