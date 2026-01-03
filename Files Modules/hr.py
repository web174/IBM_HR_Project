import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="HR Employee Attrition Analysis",
    layout="wide"
)

# -----------------------------
# Title & Introduction
# -----------------------------
st.title("📊  IBM HR Analytics Employee Attrition & Performance")
st.markdown("""
**Business Objective:**  
Employee attrition increases hiring cost, training time, and productivity loss.  
This project analyzes **key factors influencing employee attrition** using HR data
and presents insights for management decision-making.
""")

# -----------------------------
# Load Data
# -----------------------------
@st.cache_data
def load_data():
    return pd.read_csv("WA_Fn-UseC_-HR-Employee-Attrition.csv")

df = load_data()


# -----------------------------
# Sidebar Filters (FIXED)
# -----------------------------
st.sidebar.header("🔍 Filter Data")

dept_options = sorted(df["Department"].dropna().unique().tolist())
gender_options = sorted(df["Gender"].dropna().unique().tolist())

department = st.sidebar.multiselect(
    "Select Department",
    options=dept_options,
    default=dept_options
)

gender = st.sidebar.multiselect(
    "Select Gender",
    options=gender_options,
    default=gender_options
)

# Apply filters safely
filtered_df = df.copy()

if department:
    filtered_df = filtered_df[filtered_df["Department"].isin(department)]

if gender:
    filtered_df = filtered_df[filtered_df["Gender"].isin(gender)]

if filtered_df.empty:
    st.warning("⚠️ No data available for selected filters.")
    st.stop()

# -----------------------------
# Dataset Overview
# -----------------------------
st.subheader("📁 Dataset Overview")

col1, col2, col3 = st.columns(3)
col1.metric("Total Employees", filtered_df.shape[0])
col2.metric("Attrition Count", filtered_df[filtered_df["Attrition"] == "Yes"].shape[0])
col3.metric(
    "Attrition Rate (%)",
    round(
        (filtered_df[filtered_df["Attrition"] == "Yes"].shape[0] / filtered_df.shape[0]) * 100,
        2
    )
)

st.dataframe(filtered_df.head())

# -----------------------------
# Data Quality Check
# -----------------------------
st.subheader("🧹 Data Quality Check")

if filtered_df.isnull().sum().sum() == 0:
    st.success("✅ No missing values found in the dataset.")
else:
    st.warning("⚠️ Missing values detected.")
    st.write(filtered_df.isnull().sum())

# -----------------------------
# Exploratory Data Analysis
# -----------------------------
st.subheader("📊 Exploratory Data Analysis")

# Age Distribution
st.markdown("### Age Distribution")
fig, ax = plt.subplots()
sns.histplot(filtered_df["Age"], bins=20, kde=True, ax=ax)
st.pyplot(fig)

# Attrition by Department
st.markdown("### Attrition by Department")
fig, ax = plt.subplots()
sns.countplot(
    data=filtered_df,
    x="Department",
    hue="Attrition",
    ax=ax
)
st.pyplot(fig)

# Monthly Income vs Attrition
st.markdown("### Monthly Income vs Attrition")
fig, ax = plt.subplots()
sns.boxplot(
    data=filtered_df,
    x="Attrition",
    y="MonthlyIncome",
    ax=ax
)
st.pyplot(fig)

# -----------------------------
# Key Insights
# -----------------------------
st.subheader("📌 Key Insights")

st.markdown("""
- Employees with **lower monthly income** show higher attrition.
- Certain departments experience **higher attrition pressure**.
- Younger employees tend to switch jobs more frequently.
- Work-life balance and job satisfaction are critical retention drivers.
""")

# -----------------------------
# Business Recommendations
# -----------------------------
st.subheader("💡 Business Recommendations")

st.markdown("""
1. Improve compensation structure for high-attrition roles.
2. Introduce targeted retention programs for early-career employees.
3. Strengthen work-life balance policies.
4. Use predictive models to flag high-risk employees early.
""")

# -----------------------------
# Footer
# -----------------------------
st.markdown("---")
st.caption("Developed as an end-to-end HR Analytics project using Python & Streamlit")