# ==========================================
# SMARTSTOCK AI - DATE RANGE FILTER
# ==========================================

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import os

st.set_page_config(
    page_title="SmartStock AI Dashboard",
    page_icon="\U0001F4E6",
    layout="wide"
)

# ==========================================
# LOAD PREMIUM DASHBOARD CSS
# ==========================================

CSS_PATH = os.path.join(
    os.path.dirname(__file__),
    "style.css"
)

if os.path.exists(CSS_PATH):
    with open(CSS_PATH, "r", encoding="utf-8") as css_file:
        st.markdown(
            f"<style>{css_file.read()}</style>",
            unsafe_allow_html=True
        )

st.markdown("""
<div class="ss-hero">
    <div class="ss-hero-top">
        <span class="ss-live-dot"></span>
        <span class="ss-eyebrow">INTELLIGENT RETAIL ANALYTICS</span>
        <span class="ss-hero-chip">AI POWERED</span>
    </div>
    <h1>SmartStock <span>AI</span></h1>
    <p>Sales Forecasting <span class="ss-hero-divider">/</span> Intelligent Inventory Management</p>
    <div class="ss-hero-foot">
        <span>REAL-TIME BUSINESS INSIGHTS</span>
        <span class="ss-hero-line"></span>
        <span>SMARTER STOCK DECISIONS</span>
    </div>
</div>
""", unsafe_allow_html=True)

DATA_PATH = os.path.join(
    os.path.dirname(__file__),
    "..", "data", "processed",
    "smartstock_final_dataset.csv"
)

@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)

df = load_data()
df["Date"] = pd.to_datetime(df["Date"])

# Inventory Calculations
df["Required_Stock"] = (
    df["Demand Forecast"] - df["Inventory Level"]
).clip(lower=0)

df["Replenishment_Priority"] = np.select(
    [
        df["Required_Stock"] >= 10,
        df["Required_Stock"] >= 5,
        df["Required_Stock"] > 0
    ],
    [
        "High Priority",
        "Medium Priority",
        "Low Priority"
    ],
    default="No Replenishment"
)

# Sidebar Filters
st.sidebar.markdown("""
<div class="ss-sidebar-brand">
    <div class="ss-sidebar-icon">✦</div>
    <div>
        <div class="ss-sidebar-title">SMARTSTOCK <span>AI</span></div>
        <div class="ss-sidebar-subtitle">CONTROL CENTER</div>
    </div>
</div>
<div class="ss-sidebar-section">DASHBOARD FILTERS</div>
""", unsafe_allow_html=True)

selected_category = st.sidebar.multiselect(
    "Select Category",
    sorted(df["Category"].unique()),
    default=sorted(df["Category"].unique())
)

selected_region = st.sidebar.multiselect(
    "Select Region",
    sorted(df["Region"].unique()),
    default=sorted(df["Region"].unique())
)

selected_product = st.sidebar.multiselect(
    "Select Product",
    sorted(df["Product ID"].unique()),
    default=sorted(df["Product ID"].unique())
)

# Date Filter
min_date = df["Date"].min().date()
max_date = df["Date"].max().date()

selected_dates = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

# Apply Filters
filtered_df = df[
    (df["Category"].isin(selected_category)) &
    (df["Region"].isin(selected_region)) &
    (df["Product ID"].isin(selected_product))
].copy()

if len(selected_dates) == 2:
    start_date, end_date = selected_dates

    filtered_df = filtered_df[
        (filtered_df["Date"].dt.date >= start_date) &
        (filtered_df["Date"].dt.date <= end_date)
    ]

st.success("SmartStock AI Dashboard Loaded Successfully!")

# KPI Metrics
col1, col2, col3, col4 = st.columns(4)

col1.metric("Filtered Records", f"{len(filtered_df):,}")
col2.metric("Products", filtered_df["Product ID"].nunique())
col3.metric(
    "Required Stock",
    f"{filtered_df['Required_Stock'].sum():,.2f}"
)
col4.metric(
    "High Priority",
    f"{(filtered_df['Replenishment_Priority'] == 'High Priority').sum():,}"
)

st.markdown("---")

# ==========================================
# PREMIUM 2x2 SALES & INVENTORY CHARTS
# ==========================================

chart_colors = [
    "#8B5CF6",
    "#3B82F6",
    "#06B6D4",
    "#10B981",
    "#F59E0B"
]

# Shared premium Plotly styling
def apply_premium_chart_theme(fig):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            color="#E2E8F0",
            family="Inter, sans-serif",
            size=12
        ),
        title_font=dict(size=18, color="#F8FAFC"),
        margin=dict(l=20, r=20, t=65, b=35),
        transition_duration=650,
        hoverlabel=dict(
            bgcolor="#172033",
            font_color="#F8FAFC"
        )
    )
    return fig


# Two charts per row
chart_col1, chart_col2 = st.columns(2, gap="large")


# ==========================================
# 1. CATEGORY-WISE SALES
# ==========================================

category_sales = (
    filtered_df.groupby("Category")["Units Sold"]
    .sum()
    .reset_index()
)

fig1 = px.bar(
    category_sales,
    x="Category",
    y="Units Sold",
    color="Category",
    title="Category-wise Sales",
    color_discrete_sequence=chart_colors,
    text_auto=".2s"
)

fig1.update_traces(
    marker_line_width=0,
    hovertemplate="<b>%{x}</b><br>Units Sold: %{y:,.0f}<extra></extra>"
)

fig1.update_layout(
    showlegend=False,
    xaxis=dict(showgrid=False, title="Category"),
    yaxis=dict(
        title="Units Sold",
        gridcolor="rgba(148,163,184,0.14)"
    )
)

apply_premium_chart_theme(fig1)

with chart_col1:
    st.plotly_chart(fig1, width="stretch")


# ==========================================
# 2. REGION-WISE SALES
# ==========================================

region_sales = (
    filtered_df.groupby("Region")["Units Sold"]
    .sum()
    .reset_index()
)

fig2 = px.pie(
    region_sales,
    names="Region",
    values="Units Sold",
    title="Region-wise Sales Distribution",
    hole=0.55,
    color_discrete_sequence=chart_colors
)

fig2.update_traces(
    textposition="inside",
    textinfo="percent+label",
    marker=dict(
        line=dict(color="#111827", width=2)
    ),
    hovertemplate="<b>%{label}</b><br>Units Sold: %{value:,.0f}<br>Share: %{percent}<extra></extra>"
)

fig2.update_layout(
    legend=dict(
        orientation="h",
        yanchor="bottom",
        y=-0.18,
        xanchor="center",
        x=0.5
    )
)

apply_premium_chart_theme(fig2)

with chart_col2:
    st.plotly_chart(fig2, width="stretch")


# ==========================================
# 3. MONTHLY SALES TREND
# ==========================================

filtered_df["Month"] = (
    filtered_df["Date"].dt.to_period("M").astype(str)
)

monthly_sales = (
    filtered_df.groupby("Month")["Units Sold"]
    .sum()
    .reset_index()
)

fig3 = px.line(
    monthly_sales,
    x="Month",
    y="Units Sold",
    markers=True,
    title="Monthly Sales Trend",
    color_discrete_sequence=["#06B6D4"]
)

fig3.update_traces(
    line=dict(width=3, color="#06B6D4"),
    marker=dict(
        size=7,
        color="#8B5CF6",
        line=dict(width=1, color="#F8FAFC")
    ),
    hovertemplate="<b>%{x}</b><br>Units Sold: %{y:,.0f}<extra></extra>"
)

fig3.update_layout(
    xaxis=dict(
        title="Month",
        showgrid=False,
        tickangle=-35
    ),
    yaxis=dict(
        title="Units Sold",
        gridcolor="rgba(148,163,184,0.14)"
    )
)

apply_premium_chart_theme(fig3)

# Second row
chart_col3, chart_col4 = st.columns(2, gap="large")

with chart_col3:
    st.plotly_chart(fig3, width="stretch")


# ==========================================
# 4. REPLENISHMENT PRIORITY
# ==========================================

priority_summary = (
    filtered_df["Replenishment_Priority"]
    .value_counts()
    .reset_index()
)

priority_summary.columns = ["Priority", "Records"]

priority_colors = {
    "High Priority": "#EF4444",
    "Medium Priority": "#F59E0B",
    "Low Priority": "#06B6D4",
    "No Replenishment": "#10B981"
}

fig4 = px.pie(
    priority_summary,
    names="Priority",
    values="Records",
    title="Replenishment Priority Distribution",
    hole=0.55,
    color="Priority",
    color_discrete_map=priority_colors
)

fig4.update_traces(
    textposition="inside",
    textinfo="percent+label",
    marker=dict(
        line=dict(color="#111827", width=2)
    ),
    hovertemplate="<b>%{label}</b><br>Records: %{value:,}<br>Share: %{percent}<extra></extra>"
)

fig4.update_layout(
    legend=dict(
        orientation="h",
        yanchor="bottom",
        y=-0.18,
        xanchor="center",
        x=0.5
    )
)

apply_premium_chart_theme(fig4)

with chart_col4:
    st.plotly_chart(fig4, width="stretch")


# Filtered Data
st.header(" Filtered Inventory Data")

st.dataframe(
    filtered_df[
        [
            "Date",
            "Product ID",
            "Category",
            "Region",
            "Inventory Level",
            "Demand Forecast",
            "Required_Stock",
            "Replenishment_Priority"
        ]
    ].head(100),
    width='stretch',
    hide_index=True
)

st.caption("Showing maximum 100 matching records.")
# ==========================================
# DOWNLOAD FILTERED INVENTORY DATA
# ==========================================

st.markdown("---")

st.header(" Download Inventory Report")

csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Filtered Data (CSV)",
    data=csv_data,
    file_name="SmartStock_Inventory_Report.csv",
    mime="text/csv"
)
# ==========================================
# TOP 20 INVENTORY RECOMMENDATIONS
# ==========================================

st.markdown("---")

st.header(" Top 20 Stock Replenishment Recommendations")

recommendation_df = filtered_df[
    filtered_df["Required_Stock"] > 0
].copy()

recommendation_df = recommendation_df.sort_values(
    by="Required_Stock",
    ascending=False
)

recommendation_df["Recommendation"] = recommendation_df[
    "Replenishment_Priority"
].map({
    "High Priority": "Urgent Reorder",
    "Medium Priority": "Plan Reorder",
    "Low Priority": "Monitor Stock"
})

# Round numeric recommendation values to 2 decimal places
recommendation_df["Demand Forecast"] = recommendation_df["Demand Forecast"].round(2)
recommendation_df["Required_Stock"] = recommendation_df["Required_Stock"].round(2)

st.dataframe(
    recommendation_df[
        [
            "Product ID",
            "Category",
            "Region",
            "Inventory Level",
            "Demand Forecast",
            "Required_Stock",
            "Replenishment_Priority",
            "Recommendation"
        ]
    ].head(20),
    width='stretch',
    hide_index=True
)

st.caption("Showing the 20 products with the highest required stock.")
# ==========================================
# SMARTSTOCK AI - BUSINESS INSIGHTS
# ==========================================

st.markdown("---")

st.header(" SmartStock AI - Business Insights")

total_required = filtered_df["Required_Stock"].sum()

high_count = (
    filtered_df["Replenishment_Priority"] == "High Priority"
).sum()

low_stock_count = (
    filtered_df["Required_Stock"] > 0
).sum()

top_category = (
    filtered_df.groupby("Category")["Units Sold"]
    .sum()
    .idxmax()
    if not filtered_df.empty else "N/A"
)

top_region = (
    filtered_df.groupby("Region")["Units Sold"]
    .sum()
    .idxmax()
    if not filtered_df.empty else "N/A"
)

col1, col2 = st.columns(2)

with col1:
    st.subheader(" Sales Insights")
    st.write(f" Highest Sales Category: **{top_category}**")
    st.write(f" Highest Sales Region: **{top_region}**")

with col2:
    st.subheader(" Inventory Insights")
    st.write(f" High Priority Records: **{high_count:,}**")
    st.write(f" Records Requiring Stock: **{low_stock_count:,}**")
    st.write(f" Total Required Stock: **{total_required:,.2f}**")

st.success(
    "SmartStock AI helps businesses make smarter sales and inventory decisions."
)
# ==========================================
# MACHINE LEARNING MODEL PERFORMANCE
# ==========================================

st.markdown("---")

st.header(" Machine Learning Model Performance")

st.info("Selected Model: Linear Regression")

col1, col2, col3, col4 = st.columns(4)

col1.metric("MAE", "68.59")
col2.metric("MSE", "7,674.61")
col3.metric("RMSE", "87.60")
col4.metric("R-squared Score", "0.3447")

st.subheader(" Model Comparison")

model_comparison = pd.DataFrame({
    "Model": [
        "Linear Regression",
        "Random Forest",
        "Decision Tree",
        "XGBoost"
    ],
    "MAE": [68.95, 69.25, 70.58, 69.23],
    "RMSE": [88.09, 88.72, 90.93, 88.62],
    "R2 Score": [0.3445, 0.3351, 0.3016, 0.3366]
})

fig5 = px.bar(
    model_comparison,
    x="Model",
    y="RMSE",
    color="Model",
    title="Machine Learning Models - RMSE Comparison",
    color_discrete_sequence=["#8B5CF6", "#3B82F6", "#06B6D4", "#10B981"],
    text_auto=".2f"
)

fig5.update_layout(
    template="plotly_dark",
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(color="#E2E8F0", family="Inter"),
    title_font=dict(size=18, color="#F8FAFC"),
    margin=dict(l=20, r=20, t=60, b=35),
    showlegend=False,
    xaxis=dict(showgrid=False),
    yaxis=dict(gridcolor="rgba(148,163,184,0.12)")
)
fig5.update_traces(textposition="outside")

st.plotly_chart(fig5, width="stretch")

st.dataframe(
    model_comparison,
    width='stretch',
    hide_index=True
)

st.caption(
    "The headline metrics above are from the chronological Linear Regression Pipeline. "
    "The comparison table below contains earlier experiments using a random split, "
    "so those model scores are not directly comparable with the chronological result. "
    "Model performance remains experimental and requires further validation."
)
# ==========================================
# ACTUAL VS PREDICTED SALES - REAL ML MODEL
# ==========================================

st.markdown("---")

st.header(" Actual vs Predicted Sales")

PREDICTION_PATH = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "..",
        "reports",
        "chronological_test_predictions.csv"
    )
)

if os.path.exists(PREDICTION_PATH):

    prediction_df = pd.read_csv(PREDICTION_PATH)
    prediction_df["Date"] = pd.to_datetime(prediction_df["Date"])

    # Apply the available dashboard filters to prediction records.
    prediction_filtered_df = prediction_df[
        (prediction_df["Category"].isin(selected_category)) &
        (prediction_df["Product ID"].isin(selected_product))
    ].copy()

    if len(selected_dates) == 2:
        prediction_start, prediction_end = selected_dates
        prediction_filtered_df = prediction_filtered_df[
            (prediction_filtered_df["Date"].dt.date >= prediction_start) &
            (prediction_filtered_df["Date"].dt.date <= prediction_end)
        ]

    if prediction_filtered_df.empty:
        st.warning(
            "No prediction records match the selected category, product, "
            "and date filters. Please change the dashboard filters."
        )
    else:
        metric_col1, metric_col2, metric_col3 = st.columns(3)

        metric_col1.metric(
            "Test Predictions",
            f"{len(prediction_filtered_df):,}"
        )

        metric_col2.metric(
            "Average Actual Sales",
            f"{prediction_filtered_df['Actual Units Sold'].mean():.2f}"
        )

        metric_col3.metric(
            "Average Predicted Sales",
            f"{prediction_filtered_df['Predicted Units Sold'].mean():.2f}"
        )

        # Aggregate daily averages for a readable chart.
        chart_df = (
            prediction_filtered_df.groupby("Date")[
                ["Actual Units Sold", "Predicted Units Sold"]
            ]
            .mean()
            .reset_index()
        )

        fig6 = px.line(
            chart_df,
            x="Date",
            y=["Actual Units Sold", "Predicted Units Sold"],
            markers=True,
            title="Actual vs Predicted Daily Average Units Sold",
            labels={
                "Date": "Date",
                "value": "Average Units Sold",
                "variable": "Sales Type"
            }
        )

        fig6.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#E2E8F0", family="Inter"),
            title_font=dict(size=18, color="#F8FAFC"),
            margin=dict(l=20, r=20, t=60, b=40),
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
            xaxis=dict(showgrid=False),
            yaxis=dict(gridcolor="rgba(148,163,184,0.12)")
        )
        fig6.update_traces(line=dict(width=2.5), marker=dict(size=5))
        st.plotly_chart(fig6, width="stretch")

        st.caption(
            "Based on the 14,700-row chronological test set generated by the "
            "trained Linear Regression Pipeline. The chart shows daily averages. "
            "Region filtering is not applied because Region is not included "
            "in the prediction CSV."
        )

        with st.expander("View Real Model Prediction Records"):
            st.dataframe(
                prediction_filtered_df.head(100),
                width='stretch',
                hide_index=True
            )

else:
    st.warning(
        "Prediction CSV not found. Expected file: "
        "reports/chronological_test_predictions.csv"
    )
# ==========================================
# INVENTORY PRIORITY SUMMARY
# ==========================================

st.markdown("---")

st.header(" Priority-wise Inventory Summary")

priority_stock = (
    filtered_df.groupby("Replenishment_Priority")
    .agg(
        Total_Records=("Product ID", "count"),
        Total_Required_Stock=("Required_Stock", "sum")
    )
    .reset_index()
)

priority_stock = priority_stock.sort_values(
    by="Total_Required_Stock",
    ascending=False
)

st.dataframe(
    priority_stock,
    width='stretch',
    hide_index=True
)

fig7 = px.bar(
    priority_stock,
    x="Replenishment_Priority",
    y="Total_Required_Stock",
    color="Replenishment_Priority",
    title="Required Stock by Replenishment Priority",
    text_auto=".2f",
    color_discrete_map={
        "High Priority": "#EF4444",
        "Medium Priority": "#F59E0B",
        "Low Priority": "#06B6D4",
        "No Replenishment": "#10B981"
    }
)

fig7.update_layout(
    template="plotly_dark",
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(color="#E2E8F0", family="Inter"),
    title_font=dict(size=18, color="#F8FAFC"),
    margin=dict(l=20, r=20, t=60, b=35),
    showlegend=False,
    xaxis=dict(showgrid=False),
    yaxis=dict(gridcolor="rgba(148,163,184,0.12)")
)
fig7.update_traces(textposition="outside")

st.plotly_chart(fig7, width="stretch")
# ==========================================
# STOCK STATUS DISTRIBUTION
# ==========================================

st.markdown("---")

st.header(" Stock Status Distribution")

stock_status_df = filtered_df.copy()

stock_status_df["Stock_Status"] = np.where(
    stock_status_df["Required_Stock"] > 0,
    "Low Stock",
    "Sufficient Stock"
)

stock_summary = (
    stock_status_df["Stock_Status"]
    .value_counts()
    .reset_index()
)

stock_summary.columns = ["Stock Status", "Records"]

fig8 = px.pie(
    stock_summary,
    names="Stock Status",
    values="Records",
    title="Low Stock vs Sufficient Stock",
    hole=0.55,
    color="Stock Status",
    color_discrete_map={
        "Low Stock": "#F59E0B",
        "Sufficient Stock": "#06B6D4"
    }
)

fig8.update_traces(
    textposition="inside",
    textinfo="percent+label",
    marker=dict(line=dict(color="#111827", width=2))
)
fig8.update_layout(
    template="plotly_dark",
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(color="#E2E8F0", family="Inter"),
    title_font=dict(size=18, color="#F8FAFC"),
    margin=dict(l=20, r=20, t=60, b=25),
    legend=dict(orientation="h", yanchor="bottom", y=-0.12)
)

st.plotly_chart(fig8, width="stretch")

st.dataframe(
    stock_summary,
    width='stretch',
    hide_index=True
)
# ==========================================
# PROJECT INFORMATION
# ==========================================

st.markdown("---")

st.header(" About SmartStock AI")

st.write("""
**SmartStock AI** is an AI-powered Sales Forecasting
and Intelligent Inventory Management System.

It analyzes retail sales data, predicts product demand,
identifies stock shortages and provides inventory
replenishment recommendations.
""")

st.subheader(" Technology Stack")

col1, col2, col3 = st.columns(3)

with col1:
    st.write("**Programming**")
    st.write("Python, Pandas, NumPy")

with col2:
    st.write("**Machine Learning**")
    st.write("Scikit-learn, XGBoost")

with col3:
    st.write("**Dashboard**")
    st.write("Streamlit, Plotly")

st.subheader(" Key Features")

st.write("""
- Sales Data Analysis
- Machine Learning Model Comparison
- Demand Prediction
- Inventory Stock Analysis
- Replenishment Priority Classification
- Interactive Dashboard Filters
- CSV Inventory Report Download
""")

st.markdown("---")

st.caption(
    "SmartStock AI | Data Science & Machine Learning Portfolio Project | 2026"
)
