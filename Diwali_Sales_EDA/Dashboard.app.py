
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(
    page_title="Diwali Sales Dashboard",
    page_icon="🪔",
    layout="wide"
)

st.markdown("""
<style>
    .main {
        background-color: #faf8f4;
    }

    [data-testid="stMetric"] {
        background: #ffffff;
        border: 1px solid #eee4d5;
        padding: 16px;
        border-radius: 12px;
    }

    [data-testid="stMetricLabel"] {
        color: #5c4638 !important;
        font-weight: 600;
    }

    [data-testid="stMetricValue"] {
        color: #38291f !important;
        font-weight: 700;
    }

    [data-testid="stMetricDelta"] {
        color: #5c4638 !important;
    }

    h1, h2, h3 {
        color: #38291f;
    }
</style>
""", unsafe_allow_html=True)

st.title("🪔 Diwali Sales Analysis Dashboard")
st.caption("CodeAlpha Internship Project | Exploratory Data Analysis")


@st.cache_data
def load_data(uploaded_file=None):
    if uploaded_file is not None:
        data = pd.read_csv(uploaded_file, encoding="unicode_escape")
    else:
        data_path = Path(__file__).parent / "Diwali_Sales_Data.csv"
        data = pd.read_csv(data_path, encoding="unicode_escape")

    data = data.drop(columns=["Status", "unnamed1"], errors="ignore")
    data = data.drop_duplicates()
    data["Amount"] = pd.to_numeric(data["Amount"], errors="coerce")
    data = data.dropna(subset=["Amount"])

    return data


with st.sidebar:
    st.header("Dashboard Filters")

    uploaded_file = st.file_uploader(
        "Upload another Diwali sales CSV (optional)",
        type=["csv"]
    )

try:
    df = load_data(uploaded_file)

except Exception as error:
    st.error(f"Unable to load the dataset: {error}")
    st.stop()


with st.sidebar:

    def add_filter(label, column):
        values = sorted(
            df[column].dropna().astype(str).unique().tolist()
        )
        return st.multiselect(label, values, default=values)

    genders = add_filter("Gender", "Gender")
    age_groups = add_filter("Age Group", "Age Group")
    states = add_filter("State", "State")
    zones = add_filter("Zone", "Zone")
    occupations = add_filter("Occupation", "Occupation")
    categories = add_filter("Product Category", "Product_Category")


filtered = df[
    df["Gender"].astype(str).isin(genders)
    & df["Age Group"].astype(str).isin(age_groups)
    & df["State"].astype(str).isin(states)
    & df["Zone"].astype(str).isin(zones)
    & df["Occupation"].astype(str).isin(occupations)
    & df["Product_Category"].astype(str).isin(categories)
].copy()


if filtered.empty:
    st.warning(
        "No records match the selected filters. Please adjust the filters."
    )
    st.stop()


total_sales = filtered["Amount"].sum()
total_customers = filtered["User_ID"].nunique()
total_records = len(filtered)
total_orders = filtered["Orders"].sum()


m1, m2, m3, m4 = st.columns(4)

m1.metric("Total Sales", f"₹{total_sales:,.0f}")
m2.metric("Unique Customers", f"{total_customers:,}")
m3.metric("Records", f"{total_records:,}")
m4.metric("Orders", f"{total_orders:,.0f}")


st.divider()


left, right = st.columns(2)

with left:
    gender_sales = filtered.groupby(
        "Gender", as_index=False
    )["Amount"].sum()

    fig = px.pie(
        gender_sales,
        names="Gender",
        values="Amount",
        title="Sales Contribution by Gender",
        hole=0.45
    )

    st.plotly_chart(fig, use_container_width=True)


with right:
    age_sales = filtered.groupby(
        "Age Group", as_index=False
    )["Amount"].sum()

    age_sales = age_sales.sort_values(
        "Amount", ascending=False
    )

    fig = px.bar(
        age_sales,
        x="Age Group",
        y="Amount",
        title="Age Group-wise Sales",
        text_auto=".2s"
    )

    fig.update_layout(
        xaxis_title="Age Group",
        yaxis_title="Sales (₹)"
    )

    st.plotly_chart(fig, use_container_width=True)


left, right = st.columns(2)

with left:
    category_sales = filtered.groupby(
        "Product_Category", as_index=False
    )["Amount"].sum()

    category_sales = category_sales.sort_values(
        "Amount", ascending=True
    )

    fig = px.bar(
        category_sales,
        x="Amount",
        y="Product_Category",
        orientation="h",
        title="Product Category-wise Sales",
        text_auto=".2s"
    )

    fig.update_layout(
        xaxis_title="Sales (₹)",
        yaxis_title="Product Category"
    )

    st.plotly_chart(fig, use_container_width=True)


with right:
    occupation_sales = filtered.groupby(
        "Occupation", as_index=False
    )["Amount"].sum()

    occupation_sales = occupation_sales.sort_values(
        "Amount", ascending=False
    )

    fig = px.bar(
        occupation_sales,
        x="Occupation",
        y="Amount",
        title="Occupation-wise Sales",
        text_auto=".2s"
    )

    fig.update_layout(
        xaxis_title="Occupation",
        yaxis_title="Sales (₹)"
    )

    fig.update_xaxes(tickangle=-35)

    st.plotly_chart(fig, use_container_width=True)


left, right = st.columns(2)

with left:
    state_sales = filtered.groupby(
        "State", as_index=False
    )["Amount"].sum()

    state_sales = state_sales.sort_values(
        "Amount", ascending=False
    ).head(10)

    fig = px.bar(
        state_sales,
        x="State",
        y="Amount",
        title="Top 10 States by Sales",
        text_auto=".2s"
    )

    fig.update_layout(
        xaxis_title="State",
        yaxis_title="Sales (₹)"
    )

    fig.update_xaxes(tickangle=-35)

    st.plotly_chart(fig, use_container_width=True)


with right:
    zone_sales = filtered.groupby(
        "Zone", as_index=False
    )["Amount"].sum()

    zone_sales = zone_sales.sort_values(
        "Amount", ascending=False
    )

    fig = px.bar(
        zone_sales,
        x="Zone",
        y="Amount",
        title="Zone-wise Sales",
        text_auto=".2s"
    )

    fig.update_layout(
        xaxis_title="Zone",
        yaxis_title="Sales (₹)"
    )

    st.plotly_chart(fig, use_container_width=True)


left, right = st.columns(2)

with left:
    marital_sales = filtered.groupby(
        "Marital_Status", as_index=False
    )["Amount"].sum()

    marital_sales["Marital_Status"] = marital_sales[
        "Marital_Status"
    ].map({
        0: "Marital Status 0",
        1: "Marital Status 1"
    }).fillna(
        marital_sales["Marital_Status"].astype(str)
    )

    fig = px.bar(
        marital_sales,
        x="Marital_Status",
        y="Amount",
        title="Sales by Marital Status",
        text_auto=".2s"
    )

    fig.update_layout(
        xaxis_title="Marital Status",
        yaxis_title="Sales (₹)"
    )

    st.plotly_chart(fig, use_container_width=True)


with right:
    customer_count = filtered[
        "Product_Category"
    ].value_counts().rename_axis(
        "Product_Category"
    ).reset_index(
        name="Customer Records"
    )

    fig = px.bar(
        customer_count,
        x="Product_Category",
        y="Customer Records",
        title="Product Category-wise Records"
    )

    fig.update_xaxes(tickangle=-35)

    st.plotly_chart(fig, use_container_width=True)


st.subheader("Filtered Data Preview")

st.dataframe(
    filtered.head(20),
    use_container_width=True
)


csv_data = filtered.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    "Download Filtered Data as CSV",
    data=csv_data,
    file_name="filtered_diwali_sales_data.csv",
    mime="text/csv"
)


st.caption(
    "Data source: Diwali Sales Data | Prepared for CodeAlpha EDA Project"
)
