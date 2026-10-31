import os
import json
import asyncio
from datetime import datetime

import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

# ============================================================
# FINSIGHT ENGINE — Premium, balanced financial dashboard
# ============================================================

st.set_page_config(
    page_title="FinSight Engine",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------- Theme ----------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=IBM+Plex+Mono:wght@400;500;600&display=swap');

    :root {
      --bg: #0b1010;
      --surface: #111918;
      --surface2: #16211e;
      --border: #263630;
      --green: #35d69a;
      --green-soft: #17392d;
      --text: #edf4f0;
      --muted: #9aaba3;
      --amber: #e9bd70;
      --red: #ef7777;
    }

    html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
    .stApp { background: var(--bg); color: var(--text); }
    [data-testid="stHeader"] { background: rgba(11,16,16,.96); }
    [data-testid="stToolbar"] { right: 1rem; }
    .block-container {
      max-width: 1500px;
      padding-top: 2.1rem !important;
      padding-bottom: 3rem !important;
    }
    section[data-testid="stSidebar"] {
      background: #0d1412;
      border-right: 1px solid var(--border);
    }
    section[data-testid="stSidebar"] > div { padding-top: 1.5rem; }
    h1,h2,h3,h4 { color: var(--text) !important; letter-spacing: -.5px; }
    p, label, .stMarkdown { color: var(--text); }
    [data-testid="stCaptionContainer"] p { color: var(--muted) !important; }
    code, pre { font-family: 'IBM Plex Mono', monospace !important; }

    .brand-row { display:flex; align-items:center; gap:12px; margin: 2px 0 26px; }
    .brand-mark {
      width:42px;height:42px;border-radius:12px;background:var(--green);
      color:#07130e;display:flex;align-items:center;justify-content:center;
      font-weight:800;font-size:23px;
    }
    .brand-name { color:var(--text);font-size:19px;font-weight:700;letter-spacing:-.5px; }
    .brand-sub { color:var(--muted);font-family:'IBM Plex Mono';font-size:9px;letter-spacing:1.4px;margin-top:2px; }
    .topline {
      display:flex;justify-content:space-between;align-items:center;
      padding: 0 0 17px;margin-bottom:27px;border-bottom:1px solid var(--border);
      color:var(--muted);font:11px 'IBM Plex Mono',monospace;letter-spacing:1px;
    }
    .online { color:var(--green); }
    .eyebrow { color:var(--green);font:11px 'IBM Plex Mono',monospace;letter-spacing:1.7px;text-transform:uppercase;margin-bottom:9px; }
    .hero { font-size:clamp(29px,3.5vw,43px);font-weight:700;letter-spacing:-1.7px;line-height:1.13;margin:0 0 9px;color:var(--text); }
    .hero-copy { color:var(--muted);font-size:14px;margin-bottom:23px; }
    .section-head {
      display:flex;justify-content:space-between;align-items:center;
      border-bottom:1px solid var(--border);padding-bottom:10px;margin:27px 0 14px;
    }
    .section-head span:first-child { font:11px 'IBM Plex Mono';letter-spacing:1.3px;color:var(--muted); }
    .section-head span:last-child { font:10px 'IBM Plex Mono';color:var(--green); }
    .metric {
      background:linear-gradient(145deg,#14201c,#101715);
      border:1px solid var(--border);border-radius:10px;padding:17px 18px;
      min-height:128px;
    }
    .metric-label { color:var(--muted);font:10px 'IBM Plex Mono';letter-spacing:1px;text-transform:uppercase; }
    .metric-value { color:var(--text);font:600 27px 'IBM Plex Mono';margin:13px 0 6px;letter-spacing:-1px; }
    .metric-note { color:var(--green);font:10px 'IBM Plex Mono'; }
    .surface {
      background:var(--surface);border:1px solid var(--border);
      border-radius:10px;padding:18px 19px;margin-bottom:12px;
    }
    .surface-title { font-size:14px;font-weight:600;color:var(--text);margin-bottom:3px; }
    .surface-sub { color:var(--muted);font-size:11px;margin-bottom:14px; }
    .upload-box {
      background:linear-gradient(120deg,#14271f,#111a17);
      border:1px dashed #39785d;border-radius:12px;padding:17px 19px;margin:18px 0 22px;
    }
    .upload-title { font-size:15px;font-weight:600;color:var(--text);margin-bottom:4px; }
    .upload-copy { color:var(--muted);font-size:12px; }
    .insight {
      background:#13221c;border:1px solid #2a5944;border-left:3px solid var(--green);
      border-radius:7px;padding:13px 15px;margin:9px 0;color:var(--text);font-size:13px;
    }
    .warning {
      background:#241f14;border:1px solid #66502b;border-left:3px solid var(--amber);
      border-radius:7px;padding:13px 15px;margin:9px 0;color:#f0dfbd;font-size:13px;
    }
    .muted-small { color:var(--muted);font-size:11px; }
    div.stButton > button, div.stDownloadButton > button {
      border-radius:7px;font-weight:600;min-height:40px;
    }
    div.stButton > button[kind="primary"] {
      background:var(--green);color:#07130e;border:1px solid var(--green);
    }
    div.stButton > button[kind="primary"]:hover {
      background:#65e8b5;color:#07130e;border-color:#65e8b5;
    }
    div[data-testid="stFileUploader"] {
      background:#111a17;border:1px dashed #416b58;border-radius:9px;padding:9px;
    }
    div[data-testid="stFileUploader"] section { background:transparent; }
    div[data-baseweb="select"] > div {
      background:#111a17;border-color:var(--border);border-radius:7px;
    }
    [data-testid="stDataFrame"] { border:1px solid var(--border);border-radius:8px; }
    div[data-testid="stMetric"] {
      background:var(--surface);border:1px solid var(--border);
      padding:12px 14px;border-radius:8px;
    }
    div[data-testid="stMetricLabel"] { color:var(--muted); }
    div[data-testid="stMetricValue"] { color:var(--green);font-family:'IBM Plex Mono'; }
    hr { border-color:var(--border); }
    footer { visibility:hidden; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------- Helpers ----------
def read_uploaded_file(file):
    """Read CSV, Excel or JSON uploads into a DataFrame."""
    filename = file.name.lower()
    if filename.endswith(".csv"):
        return pd.read_csv(file)
    if filename.endswith((".xlsx", ".xls")):
        return pd.read_excel(file)
    if filename.endswith(".json"):
        try:
            return pd.read_json(file)
        except ValueError:
            file.seek(0)
            raw = json.load(file)
            if isinstance(raw, dict):
                raw = raw.get("data", raw.get("records", raw))
            return pd.json_normalize(raw)
    raise ValueError("Unsupported file type. Upload CSV, XLSX, XLS or JSON.")


def clean_dataframe(frame):
    frame = frame.copy()
    frame.columns = [str(c).strip() for c in frame.columns]
    frame = frame.dropna(how="all").dropna(axis=1, how="all")
    for col in frame.select_dtypes(include=["object"]).columns:
        text = frame[col].astype(str).str.strip()
        cleaned = (text.str.replace(",", "", regex=False)
                       .str.replace("₹", "", regex=False)
                       .str.replace("$", "", regex=False)
                       .str.replace("€", "", regex=False)
                       .str.replace("%", "", regex=False))
        numeric = pd.to_numeric(cleaned, errors="coerce")
        if len(frame) and numeric.notna().mean() >= 0.85:
            frame[col] = numeric
    return frame


def guess_column(columns, keywords):
    for col in columns:
        low = str(col).lower().replace("_", " ")
        if any(word in low for word in keywords):
            return col
    return None


def fmt_money(value, currency):
    if value is None or pd.isna(value):
        return "—"
    if abs(float(value)) >= 1_000_000:
        return f"{currency}{value/1_000_000:,.2f}M"
    if abs(float(value)) >= 100_000:
        return f"{currency}{value/100_000:,.2f}L"
    return f"{currency}{value:,.0f}"


def chart_theme(fig):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#111918",
        plot_bgcolor="#111918",
        font=dict(family="DM Sans", color="#a9b8b0", size=11),
        margin=dict(l=12, r=12, t=28, b=12),
        legend=dict(orientation="h", y=1.12, x=0),
        xaxis=dict(showgrid=False, zeroline=False, linecolor="#263630"),
        yaxis=dict(gridcolor="#263630", zeroline=False),
        colorway=["#35d69a", "#78a9ff", "#e9bd70", "#c29cff", "#ed8585"],
    )
    return fig


def safe_records_summary(frame, revenue_col, expense_col, profit_col, date_col, category_col):
    summary = {
        "row_count": int(len(frame)),
        "columns": [str(c) for c in frame.columns],
        "missing_values": int(frame.isna().sum().sum()),
    }
    for label, col in [("revenue_column", revenue_col), ("expense_column", expense_col), ("profit_column", profit_col)]:
        if col:
            summary[label] = str(col)
            summary[label.replace("_column", "_total")] = float(pd.to_numeric(frame[col], errors="coerce").fillna(0).sum())
    if date_col:
        dates = pd.to_datetime(frame[date_col], errors="coerce")
        if dates.notna().any():
            summary["date_range"] = [str(dates.min().date()), str(dates.max().date())]
    if category_col:
        summary["top_categories"] = (
            frame[category_col].astype(str).value_counts().head(8).to_dict()
        )
    return summary


# ---------- Sidebar ----------
with st.sidebar:
    st.markdown(
        """
        <div class="brand-row">
          <div class="brand-mark">F</div>
          <div>
            <div class="brand-name">FinSight Engine</div>
            <div class="brand-sub">FINANCIAL INTELLIGENCE</div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    page = st.radio(
        "WORKSPACE",
        ["Overview", "Financial Analytics", "AI Insights", "Data Explorer"],
        label_visibility="visible",
    )
    st.markdown("---")
    st.markdown("**Your data**")
    uploaded_file = st.file_uploader(
        "Upload a financial file",
        type=["csv", "xlsx", "xls", "json"],
        help="Supported formats: CSV, Excel and JSON.",
    )
    st.caption("Files are processed in this app session.")
    st.markdown("---")
    currency = st.selectbox("Display currency", ["₹", "$", "€", "£"], index=0)
    st.markdown("---")
    st.caption("FINSIGHT ENGINE · VERSION 1.0")


# ---------- Header ----------
st.markdown(
    """
    <div class="topline">
      <span>WORKSPACE &nbsp; / &nbsp; FINANCIAL OVERVIEW</span>
      <span class="online">● &nbsp; ANALYTICS WORKSPACE</span>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------- Empty state ----------
if uploaded_file is None:
    st.markdown('<div class="eyebrow">FINANCIAL INTELLIGENCE, SIMPLIFIED</div>', unsafe_allow_html=True)
    st.markdown('<div class="hero">Make better decisions with your financial data.</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="hero-copy">Upload a spreadsheet or data file to build an interactive financial dashboard, uncover trends and get AI-assisted insights.</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        """
        <div class="upload-box">
          <div class="upload-title">Start with your financial data</div>
          <div class="upload-copy">Use the upload area in the left panel. CSV, Excel and JSON files are supported.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown('<div class="surface"><div class="surface-title">01 · Automatic dashboard</div><div class="muted-small">Summarize revenue, expenses, profit and key metrics from your uploaded data.</div></div>', unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="surface"><div class="surface-title">02 · Visual analytics</div><div class="muted-small">Explore trends, category breakdowns and financial comparisons.</div></div>', unsafe_allow_html=True)
    with c3:
        st.markdown('<div class="surface"><div class="surface-title">03 · AI-assisted insights</div><div class="muted-small">Ask Gemini to explain patterns and suggest practical next steps.</div></div>', unsafe_allow_html=True)
    st.info("Tip: You can use the sample_data.csv file you created earlier to test the dashboard.")
    st.stop()

# ---------- Load data ----------
try:
    raw_df = read_uploaded_file(uploaded_file)
    df = clean_dataframe(raw_df)
    if df.empty:
        st.error("The uploaded file contains no usable rows.")
        st.stop()
except Exception as exc:
    st.error(f"Could not read this file: {exc}")
    st.stop()

numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
all_cols = df.columns.tolist()
if not numeric_cols:
    st.warning("I couldn't detect numeric columns. Please upload a dataset with financial amounts.")
    st.dataframe(df.head(20), width="stretch")
    st.stop()

# ---------- Smart column mapping ----------
with st.sidebar:
    st.markdown("**Financial column mapping**")
    revenue_guess = guess_column(numeric_cols, ["revenue", "sales", "income", "turnover", "amount"])
    expense_guess = guess_column(numeric_cols, ["expense", "cost", "spend", "expenditure"])
    profit_guess = guess_column(numeric_cols, ["profit", "earnings", "net income"])
    date_guess = guess_column(all_cols, ["date", "month", "period", "time"])
    category_guess = guess_column(all_cols, ["category", "department", "segment", "product", "type"])

    def choose(label, options, guess):
        choices = ["Not selected"] + list(options)
        index = choices.index(guess) if guess in choices else 0
        selected = st.selectbox(label, choices, index=index)
        return None if selected == "Not selected" else selected

    revenue_col = choose("Revenue", numeric_cols, revenue_guess)
    expense_col = choose("Expenses", numeric_cols, expense_guess)
    profit_col = choose("Profit", numeric_cols, profit_guess)
    date_col = choose("Date / period", all_cols, date_guess)
    category_col = choose("Category", all_cols, category_guess)

# ---------- Calculations ----------
def sum_col(col):
    if col is None:
        return None
    return float(pd.to_numeric(df[col], errors="coerce").fillna(0).sum())

revenue_total = sum_col(revenue_col)
expense_total = sum_col(expense_col)
profit_total = sum_col(profit_col)
if profit_total is None and revenue_total is not None and expense_total is not None:
    profit_total = revenue_total - expense_total
profit_margin = (
    (profit_total / revenue_total * 100)
    if profit_total is not None and revenue_total not in (None, 0)
    else None
)

# Use a profit series for charting when possible.
if profit_col:
    df["_FinSight_Profit"] = pd.to_numeric(df[profit_col], errors="coerce")
elif revenue_col and expense_col:
    df["_FinSight_Profit"] = (
        pd.to_numeric(df[revenue_col], errors="coerce")
        - pd.to_numeric(df[expense_col], errors="coerce")
    )

# ---------- Dataset status ----------
st.markdown(
    f"""
    <div class="surface" style="display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;">
      <div>
        <div class="muted-small">ACTIVE DATASET</div>
        <div style="font-weight:600;margin-top:4px;">{uploaded_file.name}</div>
        <div class="muted-small" style="margin-top:4px;">{len(df):,} records &nbsp; · &nbsp; {len(df.columns):,} columns</div>
      </div>
      <div style="color:#35d69a;font:11px 'IBM Plex Mono';">● READY TO ANALYZE</div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------- Reusable KPI row ----------
def show_kpis():
    kpis = [
        ("TOTAL REVENUE", fmt_money(revenue_total, currency), "From selected revenue column"),
        ("TOTAL EXPENSES", fmt_money(expense_total, currency), "From selected expense column"),
        ("NET PROFIT", fmt_money(profit_total, currency), "Calculated or selected profit"),
        ("PROFIT MARGIN", f"{profit_margin:.1f}%" if profit_margin is not None else "—", "Net profit / revenue"),
    ]
    cols = st.columns(4)
    for col, (label, value, note) in zip(cols, kpis):
        with col:
            st.markdown(
                f"""
                <div class="metric">
                  <div class="metric-label">{label}</div>
                  <div class="metric-value">{value}</div>
                  <div class="metric-note">{note}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )


def show_time_chart():
    if not date_col or not revenue_col:
        st.info("Select a date/period column and a revenue column in the sidebar to see a trend chart.")
        return
    temp = df.copy()
    temp["_date"] = pd.to_datetime(temp[date_col], errors="coerce")
    temp["_revenue"] = pd.to_numeric(temp[revenue_col], errors="coerce")
    temp = temp.dropna(subset=["_date", "_revenue"])
    if temp.empty:
        st.info("The selected date column could not be interpreted as dates.")
        return
    temp["_period"] = temp["_date"].dt.to_period("M").astype(str)
    grouped = temp.groupby("_period", as_index=False)["_revenue"].sum()
    fig = px.line(grouped, x="_period", y="_revenue", markers=True)
    fig.update_traces(line=dict(color="#35d69a", width=3), marker=dict(size=6))
    st.plotly_chart(chart_theme(fig), width="stretch")


def show_category_chart():
    value_col = revenue_col or expense_col
    if not category_col or not value_col:
        st.info("Select a category and revenue or expense column in the sidebar to see a category breakdown.")
        return
    temp = df[[category_col, value_col]].copy()
    temp[value_col] = pd.to_numeric(temp[value_col], errors="coerce")
    grouped = temp.groupby(category_col, dropna=False)[value_col].sum().reset_index()
    grouped = grouped.sort_values(value_col, ascending=False).head(10)
    fig = px.bar(grouped, x=category_col, y=value_col, color_discrete_sequence=["#35d69a"])
    fig.update_traces(marker_line_width=0)
    st.plotly_chart(chart_theme(fig), width="stretch")


# ---------- Page: Overview ----------
if page == "Overview":
    st.markdown('<div class="eyebrow">YOUR BUSINESS, AT A GLANCE</div>', unsafe_allow_html=True)
    st.markdown('<div class="hero">Financial overview</div>', unsafe_allow_html=True)
    st.markdown('<div class="hero-copy">A clear view of performance, profitability and the trends behind your numbers.</div>', unsafe_allow_html=True)

    st.markdown('<div class="section-head"><span>KEY FINANCIAL METRICS</span><span>01 / PERFORMANCE</span></div>', unsafe_allow_html=True)
    show_kpis()

    left, right = st.columns([1.45, 1])
    with left:
        st.markdown('<div class="section-head"><span>REVENUE OVER TIME</span><span>02 / TREND</span></div>', unsafe_allow_html=True)
        show_time_chart()
    with right:
        st.markdown('<div class="section-head"><span>PERFORMANCE SNAPSHOT</span><span>03 / SUMMARY</span></div>', unsafe_allow_html=True)
        if revenue_total is not None and expense_total is not None:
            comparison = pd.DataFrame({"Measure": ["Revenue", "Expenses"], "Amount": [revenue_total, expense_total]})
            fig = px.bar(comparison, x="Measure", y="Amount", color="Measure",
                         color_discrete_map={"Revenue": "#35d69a", "Expenses": "#7898ad"})
            fig.update_layout(showlegend=False)
            st.plotly_chart(chart_theme(fig), width="stretch")
        else:
            st.info("Choose revenue and expense columns in the sidebar to compare them.")

    st.markdown('<div class="section-head"><span>REVENUE BY CATEGORY</span><span>04 / MIX</span></div>', unsafe_allow_html=True)
    show_category_chart()

    # Transparent, rule-based observations (not presented as Gemini output).
    st.markdown('<div class="section-head"><span>QUICK FINANCIAL OBSERVATIONS</span><span>05 / CHECK</span></div>', unsafe_allow_html=True)
    observations = []
    if profit_total is not None:
        observations.append(("Positive aggregate profit" if profit_total >= 0 else "Negative aggregate profit",
                             f"Across the uploaded records, calculated net profit is {fmt_money(profit_total, currency)}."))
    if profit_margin is not None:
        observations.append(("Profit margin", f"The aggregate profit margin is {profit_margin:.1f}%. Compare it with your own target and previous periods."))
    if expense_total is not None and revenue_total not in (None, 0):
        ratio = expense_total / revenue_total * 100
        observations.append(("Expense-to-revenue ratio", f"Recorded expenses are {ratio:.1f}% of recorded revenue."))
    if observations:
        for title, detail in observations[:3]:
            st.markdown(f'<div class="insight"><strong>{title}</strong><br>{detail}</div>', unsafe_allow_html=True)
    else:
        st.info("Map revenue, expenses or profit columns to generate financial observations.")

# ---------- Page: Financial Analytics ----------
elif page == "Financial Analytics":
    st.markdown('<div class="eyebrow">EXPLORE THE NUMBERS</div>', unsafe_allow_html=True)
    st.markdown('<div class="hero">Financial analytics</div>', unsafe_allow_html=True)
    st.markdown('<div class="hero-copy">Explore trends and compare the financial dimensions that matter to your business.</div>', unsafe_allow_html=True)
    show_kpis()

    left, right = st.columns(2)
    with left:
        st.markdown('<div class="section-head"><span>REVENUE TREND</span><span>01 / TIME</span></div>', unsafe_allow_html=True)
        show_time_chart()
    with right:
        st.markdown('<div class="section-head"><span>CATEGORY BREAKDOWN</span><span>02 / MIX</span></div>', unsafe_allow_html=True)
        show_category_chart()

    if revenue_col and expense_col:
        st.markdown('<div class="section-head"><span>REVENUE VS EXPENSES BY RECORD</span><span>03 / COMPARISON</span></div>', unsafe_allow_html=True)
        compare = pd.DataFrame({
            "Revenue": pd.to_numeric(df[revenue_col], errors="coerce"),
            "Expenses": pd.to_numeric(df[expense_col], errors="coerce"),
        })
        compare = compare.reset_index(names="Record")
        long = compare.melt(id_vars="Record", var_name="Measure", value_name="Amount")
        fig = px.line(long, x="Record", y="Amount", color="Measure",
                      color_discrete_map={"Revenue": "#35d69a", "Expenses": "#7898ad"})
        st.plotly_chart(chart_theme(fig), width="stretch")

# ---------- Page: AI Insights ----------
elif page == "AI Insights":
    st.markdown('<div class="eyebrow">AI-ASSISTED DECISION SUPPORT</div>', unsafe_allow_html=True)
    st.markdown('<div class="hero">Your financial analyst</div>', unsafe_allow_html=True)
    st.markdown('<div class="hero-copy">Ask questions about the uploaded data and get explanations grounded in its actual figures.</div>', unsafe_allow_html=True)

    st.markdown('<div class="surface"><div class="surface-title">What would you like to understand?</div><div class="surface-sub">Examples: What are the main cost drivers? Summarize profitability. What should management investigate?</div></div>', unsafe_allow_html=True)
    question = st.text_area(
        "Ask a financial question",
        placeholder="Example: Summarize the financial performance and identify three areas management should investigate.",
        height=105,
        label_visibility="collapsed",
    )

    api_key = os.getenv("GEMINI_API_KEY", "").strip()
gemini_model = os.getenv("GEMINI_MODEL", "gemini-2.5-flash").strip()

try:
    api_key = api_key or st.secrets.get("GEMINI_API_KEY", "")
    gemini_model = st.secrets.get("GEMINI_MODEL", gemini_model)
except Exception:
    pass

    if not api_key:
        st.warning("Gemini is not configured yet. Add GEMINI_API_KEY=your_key to the .env file, save it, and restart Streamlit.")
    else:
        if st.button("Generate AI analysis", type="primary", disabled=not bool(question.strip())):
            try:
                from google import genai
                summary = safe_records_summary(df, revenue_col, expense_col, profit_col, date_col, category_col)
                # Limit the sample rows sent to the model; avoid sending the entire file.
                sample = df.head(12).replace({np.nan: None}).to_dict(orient="records")
                prompt = f"""
You are FinSight Engine's financial analysis assistant.
Use only the supplied dataset summary and sample records. Do not invent values,
trends, causes, forecasts, or facts that are not supported by the data.
Clearly distinguish observed facts from hypotheses. Mention limitations.
Do not present this as regulated investment, tax, or legal advice.

Dataset summary:
{json.dumps(summary, default=str)}

Sample rows (up to 12):
{json.dumps(sample, default=str)}

User question:
{question}

Respond in a concise executive format:
1. Direct answer
2. Evidence from the data (include figures where available)
3. Risks or caveats
4. Practical next steps
"""
                with st.spinner("Gemini is reviewing the dataset summary..."):
                    client = genai.Client(api_key=api_key)
                    response = client.models.generate_content(
                        model=gemini_model,
                        contents=prompt,
                    )
                st.markdown('<div class="section-head"><span>GEMINI ANALYSIS</span><span>GENERATED RESPONSE</span></div>', unsafe_allow_html=True)
                st.markdown(response.text or "Gemini returned an empty response.")
            except Exception as exc:
                st.error(f"Gemini request failed: {exc}")
                st.caption("Check that the API key is valid, the model is available to your key, and your internet connection is working.")

    st.markdown("---")
    st.markdown("**Automatic observations from the uploaded data**")
    if profit_total is not None:
        if profit_total >= 0:
            st.markdown(f'<div class="insight">Aggregate profit is {fmt_money(profit_total, currency)} based on the selected columns.</div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="warning">Aggregate profit is negative ({fmt_money(profit_total, currency)}). Review the selected revenue and expense fields.</div>', unsafe_allow_html=True)
    if profit_margin is not None:
        st.markdown(f'<div class="insight">Calculated aggregate profit margin: {profit_margin:.2f}%.</div>', unsafe_allow_html=True)

    # MCP is kept separate from Gemini: the local server file is not assumed to be connected.
    st.markdown('<div class="section-head"><span>MODEL CONTEXT PROTOCOL</span><span>INTEGRATION STATUS</span></div>', unsafe_allow_html=True)
    if os.path.exists("mcp_server.py"):
        st.info("mcp_server.py is present in this project. This Streamlit file does not yet call its tools; the server must be connected through an MCP client before MCP-powered actions can be claimed.")
    else:
        st.caption("No mcp_server.py file was found in the project folder.")

# ---------- Page: Data Explorer ----------
if page == "Data Explorer":
    st.markdown('<div class="eyebrow">UNDERSTAND YOUR SOURCE DATA</div>', unsafe_allow_html=True)
    st.markdown('<div class="hero">Data explorer</div>', unsafe_allow_html=True)
    st.markdown('<div class="hero-copy">Inspect, validate and export the data behind your financial dashboard.</div>', unsafe_allow_html=True)

    a, b, c = st.columns(3)
    a.metric("Records", f"{len(df):,}")
    b.metric("Columns", f"{len(df.columns):,}")
    c.metric("Missing cells", f"{int(df.isna().sum().sum()):,}")

    st.markdown('<div class="section-head"><span>DATA PREVIEW</span><span>01 / SOURCE</span></div>', unsafe_allow_html=True)
    st.dataframe(df, width="stretch", height=360)

    st.markdown('<div class="section-head"><span>STATISTICAL SUMMARY</span><span>02 / PROFILE</span></div>', unsafe_allow_html=True)
    st.dataframe(df.describe(include="all").transpose(), width="stretch")

    csv_bytes = df.to_csv(index=False).encode("utf-8")
    st.download_button(
        "Download cleaned dataset (CSV)",
        data=csv_bytes,
        file_name="finsight_cleaned_data.csv",
        mime="text/csv",
    )

# ---------- Footer ----------
st.markdown("---")
st.markdown(
    '<div style="text-align:center;color:#71847a;font:10px IBM Plex Mono;letter-spacing:1px;padding:8px 0;">FINSIGHT ENGINE &nbsp; · &nbsp; FINANCIAL INTELLIGENCE FOR CLEARER DECISIONS</div>',
    unsafe_allow_html=True,
)
