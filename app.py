from pathlib import Path
from datetime import time
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# ------------------------------------------------------------
# Afficionado Coffee Roasters | Interactive Sales Analytics
# Dataset: January-June 2023 transaction-level sales (149,116 rows)
# ------------------------------------------------------------

st.set_page_config(
    page_title="Afficionado Coffee Roasters | Sales Intelligence",
    page_icon="☕",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Brand-inspired theme: forest green, warm cream, espresso and copper.
st.markdown("""
<style>
:root {
    --forest: #244638;
    --forest-deep: #183528;
    --cream: #F4EFE5;
    --sand: #E7DFD1;
    --espresso: #30251E;
    --copper: #A9653D;
    --sage: #78927B;
    --border: #D8CDBD;
    --white: #FFFFFF;
}

/* App canvas and readable default typography */
.stApp, [data-testid="stAppViewContainer"] {
    background: var(--cream) !important;
    color: var(--espresso) !important;
}
html, body, [class*="st-"], p, li, label {
    color: var(--espresso);
}
.block-container {
    padding-top: 1.7rem;
    padding-bottom: 2.5rem;
    max-width: 1500px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: var(--sand) !important;
    border-right: 1px solid var(--border);
}
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
[data-testid="stSidebar"] [data-testid="stWidgetLabel"],
[data-testid="stSidebar"] [data-testid="stWidgetLabel"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] small {
    color: var(--espresso) !important;
}
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: var(--forest) !important;
}

/* Dashboard title banner: high-contrast warm ivory typography */
.hero {
    background: linear-gradient(115deg, #183528 0%, #244638 62%, #42664D 100%);
    border: 1px solid #355844;
    border-radius: 18px;
    padding: 1.35rem 1.6rem;
    margin: 0 0 1.25rem 0;
    box-shadow: 0 5px 18px rgba(48,37,30,.10);
}
.hero h1, .hero h1 *,
div.hero h1, div.hero h1 span {
    color: #FFF9EF !important;
    -webkit-text-fill-color: #FFF9EF !important;
    text-shadow: 0 1px 1px rgba(0,0,0,.16);
    margin: 0 0 .25rem 0;
    font-family: Georgia, serif;
    font-size: clamp(1.7rem, 3vw, 2.35rem);
    font-weight: 700 !important;
}
.hero p, .hero p * {
    color: #F0E8DA !important;
    -webkit-text-fill-color: #F0E8DA !important;
    margin: 0;
    font-size: .98rem;
}

/* Section headings and supporting text */
h1, h2, h3, [data-testid="stHeader"] {
    color: var(--forest) !important;
}
[data-testid="stMarkdownContainer"] h2,
[data-testid="stMarkdownContainer"] h3 {
    color: var(--forest) !important;
}
.section-note, .small-muted {
    color: #65584D !important;
    font-size: .88rem;
}
.insight {
    background: #E8E1D4;
    border-left: 4px solid var(--copper);
    color: var(--espresso) !important;
    padding: .85rem 1rem;
    border-radius: 8px;
    margin: .35rem 0 1rem 0;
    line-height: 1.55;
}
.insight b { color: var(--forest) !important; }

/* KPI cards */
[data-testid="stMetric"] {
    background: var(--white) !important;
    border: 1px solid var(--border);
    border-top: 4px solid var(--forest);
    border-radius: 13px;
    padding: 1rem 1rem .85rem 1rem;
    box-shadow: 0 3px 12px rgba(48,37,30,.06);
}
[data-testid="stMetricLabel"], [data-testid="stMetricLabel"] p {
    color: #65584D !important;
    font-weight: 600 !important;
}
[data-testid="stMetricValue"], [data-testid="stMetricValue"] div {
    color: var(--forest) !important;
    font-weight: 700 !important;
}
[data-testid="stMetricDelta"] { color: var(--copper) !important; }

/* Inputs: labels, selected values, menus, radio and slider */
[data-testid="stWidgetLabel"],
[data-testid="stWidgetLabel"] p,
[data-testid="stRadio"] label,
[data-testid="stCheckbox"] label {
    color: var(--espresso) !important;
    font-weight: 600 !important;
}
[data-baseweb="select"] > div,
[data-baseweb="input"] > div,
[data-testid="stDateInput"] input,
[data-testid="stTextInput"] input,
[data-testid="stNumberInput"] input,
[data-testid="stTextArea"] textarea {
    background: var(--white) !important;
    color: var(--espresso) !important;
    border-color: #CBBEAD !important;
}
[data-baseweb="select"] span,
[data-baseweb="select"] input,
[data-baseweb="select"] div {
    color: var(--espresso) !important;
}
[data-baseweb="popover"], [data-baseweb="menu"],
[role="listbox"], [role="option"] {
    background: var(--white) !important;
    color: var(--espresso) !important;
}
[role="option"]:hover { background: var(--sand) !important; }
[data-baseweb="tag"] {
    background: var(--forest) !important;
    border: 0 !important;
}
[data-baseweb="tag"] span { color: #FFFFFF !important; }
[data-testid="stRadio"] [role="radiogroup"] label p {
    color: var(--espresso) !important;
}
[data-testid="stSlider"] [data-testid="stTickBar"] { color: var(--espresso) !important; }

/* Buttons and download controls: force readable white text, including nested spans */
.stButton button, .stDownloadButton button,
.stButton button *, .stDownloadButton button * {
    background: var(--forest) !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    border: 1px solid var(--forest) !important;
    border-radius: 9px !important;
    font-weight: 700 !important;
    opacity: 1 !important;
}
.stButton button:hover, .stDownloadButton button:hover,
.stButton button:hover *, .stDownloadButton button:hover * {
    background: var(--forest-deep) !important;
    border-color: var(--forest-deep) !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}
.stDownloadButton button:focus,
.stDownloadButton button:focus-visible {
    outline: 3px solid #B77B4B !important;
    outline-offset: 2px !important;
}

/* Tables, expanders and separators */
[data-testid="stDataFrame"], [data-testid="stTable"] {
    background: var(--white);
    border: 1px solid var(--border);
    border-radius: 10px;
}
[data-testid="stExpander"] {
    background: rgba(255,255,255,.72);
    border: 1px solid var(--border);
    border-radius: 10px;
}
hr { border-color: var(--border) !important; }

/* File uploader */
[data-testid="stFileUploader"] section {
    background: rgba(255,255,255,.72);
    border: 1px dashed #B9AA97;
    border-radius: 10px;
}
[data-testid="stFileUploader"] small,
[data-testid="stFileUploader"] span { color: var(--espresso) !important; }

/* Alerts */
[data-testid="stAlert"] { color: var(--espresso) !important; }
</style>
""", unsafe_allow_html=True)

DATA_CANDIDATES = [
    Path(__file__).parent / "data" / "coffee-shop-sales-revenue.csv",
    Path(__file__).parent / "coffee-shop-sales-revenue.csv",
    Path("data/coffee-shop-sales-revenue.csv"),
    Path("coffee-shop-sales-revenue.csv"),
]

@st.cache_data(show_spinner="Loading and preparing transaction data…")
def load_data(uploaded_file=None):
    if uploaded_file is not None:
        raw = pd.read_csv(uploaded_file, sep="|")
    else:
        file_path = next((p for p in DATA_CANDIDATES if p.exists()), None)
        if file_path is None:
            return None
        raw = pd.read_csv(file_path, sep="|")

    required = {
        "transaction_id", "transaction_date", "transaction_time",
        "transaction_qty", "store_location", "unit_price",
        "product_category", "product_type", "product_detail"
    }
    missing = required.difference(raw.columns)
    if missing:
        raise ValueError("Dataset is missing required columns: " + ", ".join(sorted(missing)))

    raw["transaction_date"] = pd.to_datetime(raw["transaction_date"], errors="coerce")
    raw["transaction_time"] = raw["transaction_time"].astype(str).str.strip()
    raw["transaction_timestamp"] = pd.to_datetime(
        raw["transaction_date"].dt.strftime("%Y-%m-%d") + " " + raw["transaction_time"],
        errors="coerce"
    )
    raw["transaction_qty"] = pd.to_numeric(raw["transaction_qty"], errors="coerce")
    raw["unit_price"] = pd.to_numeric(raw["unit_price"], errors="coerce")
    raw["revenue"] = raw["transaction_qty"] * raw["unit_price"]
    raw = raw.dropna(subset=["transaction_date", "transaction_timestamp", "transaction_qty", "unit_price"])
    raw = raw[(raw["transaction_qty"] > 0) & (raw["unit_price"] >= 0)].copy()

    raw["transaction_hour"] = raw["transaction_timestamp"].dt.hour
    raw["day_of_week"] = raw["transaction_timestamp"].dt.day_name()
    raw["day_order"] = raw["transaction_timestamp"].dt.dayofweek
    raw["month"] = raw["transaction_timestamp"].dt.strftime("%b")
    raw["month_order"] = raw["transaction_timestamp"].dt.month
    raw["week_start"] = raw["transaction_date"].dt.to_period("W-SUN").dt.start_time
    raw["time_bucket"] = raw["transaction_hour"].map(
        lambda h: "Morning" if 6 <= h <= 11 else
                  "Afternoon" if 12 <= h <= 16 else
                  "Evening" if 17 <= h <= 21 else "Late hours"
    )
    return raw

st.markdown("""
<div class="hero">
  <h1>☕ Afficionado Coffee Roasters</h1>
  <p>Sales intelligence dashboard · Explore revenue, customer demand, store performance and product mix.</p>
</div>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## Dashboard filters")
    st.caption("Filters update every chart and KPI.")
    uploaded = st.file_uploader("Upload transaction CSV (optional)", type=["csv"])
    try:
        df = load_data(uploaded)
    except Exception as exc:
        st.error(str(exc))
        st.stop()

    if df is None:
        st.warning("Dataset not found. Place the pipe-delimited CSV in the project's data folder or upload it above.")
        st.code("data/coffee-shop-sales-revenue.csv")
        st.stop()

    min_date = df["transaction_date"].min().date()
    max_date = df["transaction_date"].max().date()
    date_range = st.date_input("Transaction date range", value=(min_date, max_date),
                               min_value=min_date, max_value=max_date)
    if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
        start_date, end_date = date_range
    else:
        start_date = end_date = date_range

    all_stores = sorted(df["store_location"].dropna().unique().tolist())
    stores = st.multiselect("Store location", all_stores, default=all_stores)

    all_categories = sorted(df["product_category"].dropna().unique().tolist())
    categories = st.multiselect("Product category", all_categories, default=all_categories)

    day_order_names = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    days = st.multiselect("Day of week", day_order_names, default=day_order_names)

    hour_range = st.slider("Transaction hour", min_value=0, max_value=23, value=(0, 23))
    metric_choice = st.radio("Chart measure", ["Revenue", "Transactions", "Quantity"], horizontal=False)
    st.divider()
    st.caption("Source: Afficionado Coffee Roasters transaction dataset")
    st.caption("Coverage: January–June 2023")

filtered = df[
    (df["transaction_date"].dt.date >= start_date) &
    (df["transaction_date"].dt.date <= end_date) &
    (df["store_location"].isin(stores)) &
    (df["product_category"].isin(categories)) &
    (df["day_of_week"].isin(days)) &
    (df["transaction_hour"].between(hour_range[0], hour_range[1]))
].copy()

if filtered.empty:
    st.warning("No transactions match the selected filters. Adjust the date, store, category, day or hour filters.")
    st.stop()

measure_col = {"Revenue": "revenue", "Transactions": "transaction_id", "Quantity": "transaction_qty"}[metric_choice]
measure_label = {"Revenue": "Revenue", "Transactions": "Transaction count", "Quantity": "Units sold"}[metric_choice]
currency = lambda x: f"${x:,.2f}"

# KPIs
total_revenue = filtered["revenue"].sum()
transaction_count = filtered["transaction_id"].nunique()
units_sold = filtered["transaction_qty"].sum()
avg_transaction_value = total_revenue / transaction_count if transaction_count else 0
active_days = filtered["transaction_date"].dt.date.nunique()

k1, k2, k3, k4, k5 = st.columns(5)
k1.metric("Total revenue", currency(total_revenue))
k2.metric("Transactions", f"{transaction_count:,.0f}")
k3.metric("Units sold", f"{units_sold:,.0f}")
k4.metric("Avg. transaction value", currency(avg_transaction_value))
k5.metric("Active trading days", f"{active_days:,}")

st.markdown(f"<p class='section-note'>Showing {len(filtered):,} transaction rows · {start_date} to {end_date} · {len(stores)} store(s) selected</p>", unsafe_allow_html=True)

# Overall trend
st.markdown("## 1. Sales performance over time")
left, right = st.columns([1.65, 1])
daily = filtered.groupby("transaction_date", as_index=False).agg(
    revenue=("revenue", "sum"),
    transactions=("transaction_id", "nunique"),
    quantity=("transaction_qty", "sum")
).sort_values("transaction_date")
daily["revenue_7d"] = daily["revenue"].rolling(7, min_periods=1).mean()
with left:
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=daily["transaction_date"], y=daily[measure_col if measure_col != "transaction_id" else "transactions"],
                             mode="lines", name=f"Daily {metric_choice.lower()}", line=dict(color="#2f6b50", width=1.5)))
    if metric_choice == "Revenue":
        fig.add_trace(go.Scatter(x=daily["transaction_date"], y=daily["revenue_7d"],
                                 mode="lines", name="7-day moving average", line=dict(color="#c18b4d", width=3)))
    fig.update_layout(height=340, margin=dict(l=10,r=10,t=35,b=10), hovermode="x unified",
                      title=f"Daily {metric_choice.lower()} trend", xaxis_title="", yaxis_title=measure_label,
                      legend=dict(orientation="h", y=1.12), template="plotly_white", paper_bgcolor="#FFFFFF", plot_bgcolor="#FFFFFF", font=dict(color="#30251E"), title_font=dict(color="#244638"))
    st.plotly_chart(fig, use_container_width=True)
with right:
    monthly = filtered.assign(month_start=filtered["transaction_date"].dt.to_period("M").dt.to_timestamp()).groupby("month_start", as_index=False).agg(
        revenue=("revenue", "sum"), transactions=("transaction_id", "nunique"), quantity=("transaction_qty", "sum"))
    monthly["mom_growth"] = monthly["revenue"].pct_change() * 100
    mfig = px.bar(monthly, x="month_start", y=measure_col if measure_col != "transaction_id" else "transactions",
                  title=f"Monthly {metric_choice.lower()}", color_discrete_sequence=["#47785d"])
    mfig.update_layout(height=340, margin=dict(l=10,r=10,t=35,b=10), template="plotly_white", paper_bgcolor="#FFFFFF", plot_bgcolor="#FFFFFF", font=dict(color="#30251E"), title_font=dict(color="#244638"),
                       xaxis_title="", yaxis_title=measure_label)
    st.plotly_chart(mfig, use_container_width=True)

if len(monthly) > 1:
    latest_growth = monthly["mom_growth"].iloc[-1]
    growth_text = "not available" if pd.isna(latest_growth) else f"{latest_growth:+.1f}%"
    st.markdown(f"<div class='insight'>Latest month-over-month revenue change in the selected period: <b>{growth_text}</b>. Compare the monthly bars with the daily trend to distinguish sustained growth from short-term fluctuations.</div>", unsafe_allow_html=True)

# Day of week
st.markdown("## 2. Day-of-week performance")
weekday = filtered.groupby(["day_order", "day_of_week"], as_index=False).agg(
    revenue=("revenue", "sum"),
    transactions=("transaction_id", "nunique"),
    active_days=("transaction_date", "nunique")
).sort_values("day_order")
weekday["avg_daily_revenue"] = weekday["revenue"] / weekday["active_days"].replace(0, pd.NA)
weekday["avg_daily_transactions"] = weekday["transactions"] / weekday["active_days"].replace(0, pd.NA)
w1, w2 = st.columns(2)
with w1:
    wf = px.bar(weekday, x="day_of_week", y="avg_daily_revenue", title="Average daily revenue by weekday",
                color="avg_daily_revenue", color_continuous_scale=["#dce8de", "#24583f"])
    wf.update_layout(height=330, template="plotly_white", paper_bgcolor="#FFFFFF", plot_bgcolor="#FFFFFF", font=dict(color="#30251E"), title_font=dict(color="#244638"), coloraxis_showscale=False,
                     xaxis_title="", yaxis_title="Average daily revenue")
    st.plotly_chart(wf, use_container_width=True)
with w2:
    wt = px.bar(weekday, x="day_of_week", y="avg_daily_transactions", title="Average daily transactions by weekday",
                color_discrete_sequence=["#b67b42"])
    wt.update_layout(height=330, template="plotly_white", paper_bgcolor="#FFFFFF", plot_bgcolor="#FFFFFF", font=dict(color="#30251E"), title_font=dict(color="#244638"), xaxis_title="", yaxis_title="Average daily transactions")
    st.plotly_chart(wt, use_container_width=True)

# Weekday/weekend normalized comparison
filtered["day_type"] = filtered["day_order"].map(lambda x: "Weekend" if x >= 5 else "Weekday")
daytype = filtered.groupby("day_type", as_index=False).agg(
    revenue=("revenue", "sum"), transactions=("transaction_id", "nunique"),
    active_days=("transaction_date", "nunique"))
daytype["average_daily_revenue"] = daytype["revenue"] / daytype["active_days"]
daytype["average_daily_transactions"] = daytype["transactions"] / daytype["active_days"]
d1, d2 = st.columns(2)
with d1:
    st.dataframe(daytype[["day_type","revenue","transactions","active_days","average_daily_revenue"]].round(2),
                 hide_index=True, use_container_width=True)
with d2:
    best_day = weekday.loc[weekday["avg_daily_revenue"].idxmax(), "day_of_week"]
    slow_day = weekday.loc[weekday["avg_daily_revenue"].idxmin(), "day_of_week"]
    st.markdown(f"<div class='insight'><b>Highest average daily revenue:</b> {best_day}.<br><b>Lowest average daily revenue:</b> {slow_day}.<br>Use average-per-day metrics for weekday/weekend comparisons because the two groups contain different numbers of calendar days.</div>", unsafe_allow_html=True)

# Hourly demand and heatmap
st.markdown("## 3. Hourly demand and store comparison")
hourly = filtered.groupby("transaction_hour", as_index=False).agg(
    revenue=("revenue", "sum"), transactions=("transaction_id", "nunique"), quantity=("transaction_qty", "sum"))
hourly_value = "transactions" if metric_choice == "Transactions" else ("quantity" if metric_choice == "Quantity" else "revenue")
h1, h2 = st.columns([1.1, 1.4])
with h1:
    hf = px.line(hourly, x="transaction_hour", y=hourly_value, markers=True,
                 title=f"Hourly {metric_choice.lower()} distribution",
                 color_discrete_sequence=["#2f6b50"])
    hf.update_layout(height=350, template="plotly_white", paper_bgcolor="#FFFFFF", plot_bgcolor="#FFFFFF", font=dict(color="#30251E"), title_font=dict(color="#244638"), xaxis_title="Hour of day (24-hour clock)",
                     yaxis_title=measure_label)
    st.plotly_chart(hf, use_container_width=True)
with h2:
    heat_source = filtered.groupby(["store_location", "transaction_hour"], as_index=False).agg(
        revenue=("revenue", "sum"),
        transactions=("transaction_id", "nunique"),
        quantity=("transaction_qty", "sum")
    )
    heat = heat_source.pivot_table(index="store_location", columns="transaction_hour",
                                   values=hourly_value, aggfunc="sum", fill_value=0)
    heat = heat.reindex(columns=list(range(hour_range[0], hour_range[1] + 1)), fill_value=0)
    fig_heat = px.imshow(heat, aspect="auto", color_continuous_scale="YlGn",
                         labels=dict(x="Hour of day", y="Store", color=measure_label),
                         title=f"Store × hour heatmap ({metric_choice.lower()})")
    fig_heat.update_layout(height=350, template="plotly_white", paper_bgcolor="#FFFFFF", plot_bgcolor="#FFFFFF", font=dict(color="#30251E"), title_font=dict(color="#244638"), margin=dict(l=10,r=10,t=40,b=10))
    st.plotly_chart(fig_heat, use_container_width=True)

store_hour = filtered.groupby(["store_location", "transaction_hour"], as_index=False).agg(
    revenue=("revenue", "sum"), transactions=("transaction_id", "nunique"), quantity=("transaction_qty", "sum"))
sh = px.line(store_hour, x="transaction_hour", y=hourly_value, color="store_location", markers=True,
             title=f"Hourly {metric_choice.lower()} by store",
             color_discrete_sequence=["#2f6b50", "#c18b4d", "#78927B"])
sh.update_layout(height=340, template="plotly_white", paper_bgcolor="#FFFFFF", plot_bgcolor="#FFFFFF", font=dict(color="#30251E"), title_font=dict(color="#244638"), xaxis_title="Hour of day", yaxis_title=measure_label)
st.plotly_chart(sh, use_container_width=True)

# Store performance
st.markdown("## 4. Store-level performance")
store = filtered.groupby("store_location", as_index=False).agg(
    revenue=("revenue", "sum"), transactions=("transaction_id", "nunique"),
    units=("transaction_qty", "sum"))
store["average_transaction_value"] = store["revenue"] / store["transactions"].replace(0, pd.NA)
s1, s2 = st.columns([1.15, 1])
with s1:
    sf = px.bar(store.sort_values("revenue", ascending=False), x="store_location", y="revenue",
                title="Total revenue by store", color="revenue", color_continuous_scale=["#dce8de", "#24583f"])
    sf.update_layout(height=340, template="plotly_white", paper_bgcolor="#FFFFFF", plot_bgcolor="#FFFFFF", font=dict(color="#30251E"), title_font=dict(color="#244638"), coloraxis_showscale=False,
                     xaxis_title="", yaxis_title="Revenue")
    st.plotly_chart(sf, use_container_width=True)
with s2:
    st.dataframe(store.sort_values("revenue", ascending=False).round(2), hide_index=True, use_container_width=True)
    st.caption("Average transaction value = revenue ÷ distinct transaction IDs.")

# Product performance
st.markdown("## 5. Product and category performance")
cat = filtered.groupby("product_category", as_index=False).agg(
    revenue=("revenue", "sum"), quantity=("transaction_qty", "sum"),
    transactions=("transaction_id", "nunique"))
p1, p2 = st.columns(2)
with p1:
    cf = px.bar(cat.sort_values("revenue", ascending=True), x="revenue", y="product_category",
                orientation="h", title="Revenue by product category",
                color_discrete_sequence=["#47785d"])
    cf.update_layout(height=370, template="plotly_white", paper_bgcolor="#FFFFFF", plot_bgcolor="#FFFFFF", font=dict(color="#30251E"), title_font=dict(color="#244638"), xaxis_title="Revenue", yaxis_title="")
    st.plotly_chart(cf, use_container_width=True)
with p2:
    top_n = filtered.groupby("product_type", as_index=False).agg(
        revenue=("revenue", "sum"), quantity=("transaction_qty", "sum")).nlargest(12, "revenue")
    pf = px.bar(top_n.sort_values("revenue"), x="revenue", y="product_type", orientation="h",
                title="Top 12 product types by revenue", color_discrete_sequence=["#b67b42"])
    pf.update_layout(height=370, template="plotly_white", paper_bgcolor="#FFFFFF", plot_bgcolor="#FFFFFF", font=dict(color="#30251E"), title_font=dict(color="#244638"), xaxis_title="Revenue", yaxis_title="")
    st.plotly_chart(pf, use_container_width=True)

# Detailed data and export
st.markdown("## 6. Filtered transaction data")
with st.expander("View transaction records"):
    display_cols = [c for c in ["transaction_id","transaction_date","transaction_time","store_location",
                                "product_category","product_type","product_detail","transaction_qty",
                                "unit_price","revenue","transaction_hour","day_of_week"] if c in filtered.columns]
    st.dataframe(
    filtered.sort_values(
        "transaction_timestamp",
        ascending=False
    )[display_cols],
    use_container_width=True,
    hide_index=True,
    height=360
)

csv_export = filtered.to_csv(index=False).encode("utf-8")
st.download_button("Download filtered data (CSV)", data=csv_export,
                   file_name="afficionado_filtered_sales.csv", mime="text/csv")

st.markdown("---")
st.markdown("<p class='small-muted'>Afficionado Coffee Roasters · Sales analytics prototype · Values are calculated from the selected transaction records. Revenue is transaction quantity × unit price.</p>", unsafe_allow_html=True)
