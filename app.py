import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
from datetime import datetime

# ─────────────────────────────────────────────
#  PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Global Commodities Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
#  CUSTOM CSS  — dark luxury theme
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700&family=DM+Sans:wght@300;400;500&display=swap');

:root {
    --gold: #C9A84C;
    --silver: #A8B2C1;
    --bg: #0D0F14;
    --surface: #161A23;
    --surface2: #1E2330;
    --border: #2A3045;
    --text: #E8EAF0;
    --muted: #8892A4;
}

html, body, [data-testid="stAppViewContainer"] {
    background-color: var(--bg) !important;
    color: var(--text) !important;
    font-family: 'DM Sans', sans-serif;
}

[data-testid="stSidebar"] {
    background-color: var(--surface) !important;
    border-right: 1px solid var(--border);
}

[data-testid="stSidebar"] * { color: var(--text) !important; }

h1, h2, h3 {
    font-family: 'Playfair Display', serif !important;
    color: var(--gold) !important;
}

.metric-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 20px 24px;
    position: relative;
    overflow: hidden;
}
.metric-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
    background: linear-gradient(90deg, var(--gold), transparent);
}
.metric-label {
    font-size: 11px;
    letter-spacing: 2px;
    text-transform: uppercase;
    color: var(--muted);
    margin-bottom: 6px;
}
.metric-value {
    font-size: 28px;
    font-weight: 600;
    color: var(--text);
    font-family: 'Playfair Display', serif;
}
.metric-change {
    font-size: 13px;
    margin-top: 4px;
    font-weight: 500;
}
.positive { color: #4CAF82; }
.negative { color: #E05C5C; }

.section-title {
    font-family: 'Playfair Display', serif;
    font-size: 20px;
    color: var(--gold);
    border-bottom: 1px solid var(--border);
    padding-bottom: 10px;
    margin-bottom: 20px;
}

[data-testid="stSelectbox"] > div,
[data-testid="stMultiSelect"] > div {
    background-color: var(--surface2) !important;
    border-color: var(--border) !important;
    color: var(--text) !important;
}

div[data-baseweb="select"] * { background-color: var(--surface2) !important; color: var(--text) !important; }

.stMarkdown hr { border-color: var(--border); }

footer { visibility: hidden; }

.insight-box {
    background: linear-gradient(135deg, #1a1f2e, #131720);
    border: 1px solid var(--border);
    border-left: 3px solid var(--gold);
    border-radius: 8px;
    padding: 16px 20px;
    margin: 8px 0;
    font-size: 14px;
    color: var(--muted);
    line-height: 1.7;
}
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  DATA LOADING
# ─────────────────────────────────────────────
@st.cache_data
def load_data():
    df = pd.read_csv("commodities_data.csv", parse_dates=["Date"])
    units = {
        "Gold": "USD/oz", "Silver": "USD/oz", "Oil_WTI": "USD/bbl",
        "Copper": "USD/lb", "Platinum": "USD/oz", "Natural_Gas": "USD/MMBtu"
    }
    return df, units

df, UNITS = load_data()

COMMODITIES = ["Gold", "Silver", "Oil_WTI", "Copper", "Platinum", "Natural_Gas"]
LABELS = {
    "Gold": "Gold", "Silver": "Silver", "Oil_WTI": "Crude Oil (WTI)",
    "Copper": "Copper", "Platinum": "Platinum", "Natural_Gas": "Natural Gas"
}
COLORS = {
    "Gold": "#C9A84C", "Silver": "#A8B2C1", "Oil_WTI": "#E05C5C",
    "Copper": "#D4845A", "Platinum": "#7BAFD4", "Natural_Gas": "#4CAF82"
}
ICONS = {
    "Gold": "🥇", "Silver": "🥈", "Oil_WTI": "🛢️",
    "Copper": "🔶", "Platinum": "#️⃣", "Natural_Gas": "🔥"
}

PLOTLY_LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="DM Sans", color="#8892A4"),
    xaxis=dict(gridcolor="#1E2330", showgrid=True, zeroline=False),
    yaxis=dict(gridcolor="#1E2330", showgrid=True, zeroline=False),
    margin=dict(l=10, r=10, t=40, b=10),
    hovermode="x unified",
)

# ─────────────────────────────────────────────
#  SIDEBAR
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("## ⚙️ Dashboard Controls")
    st.markdown("---")

    selected_commodities = st.multiselect(
        "Select Commodities",
        options=COMMODITIES,
        default=COMMODITIES,
        format_func=lambda x: f"{ICONS[x]} {LABELS[x]}",
    )

    min_date = df["Date"].min().date()
    max_date = df["Date"].max().date()

    date_range = st.select_slider(
        "Time Period",
        options=pd.date_range(min_date, max_date, freq="MS").date.tolist(),
        value=(min_date, max_date),
    )

    normalize = st.toggle("Normalize to 100 (relative performance)", value=False)

    st.markdown("---")
    st.markdown("**Data Source**")
    st.markdown(
        "<div style='font-size:12px;color:#8892A4;'>Simulated dataset based on real market trends (2020–2024). "
        "Reflects COVID-19 crash, 2021 supply shocks, 2022 energy crisis, and post-2022 recovery.</div>",
        unsafe_allow_html=True,
    )

if not selected_commodities:
    st.warning("Please select at least one commodity.")
    st.stop()

# Filter data by date
mask = (df["Date"].dt.date >= date_range[0]) & (df["Date"].dt.date <= date_range[1])
dff = df[mask].copy()

# ─────────────────────────────────────────────
#  HEADER
# ─────────────────────────────────────────────
st.markdown("""
<div style='padding: 24px 0 16px 0'>
    <div style='font-size:11px;letter-spacing:3px;text-transform:uppercase;color:#8892A4;margin-bottom:6px'>
        TARMEEZ CAPITAL · DATA ANALYST ASSESSMENT
    </div>
    <h1 style='margin:0;font-size:38px;'>Global Commodities Dashboard</h1>
    <div style='color:#8892A4;font-size:14px;margin-top:6px;'>
        Price trends, performance analysis & market insights across 6 major commodities · Jan 2020 – Dec 2024
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# ─────────────────────────────────────────────
#  KPI CARDS
# ─────────────────────────────────────────────
def get_kpi(commodity):
    d = dff[commodity].dropna()
    if len(d) < 2:
        return None, None, None
    latest = d.iloc[-1]
    prev = d.iloc[-2]
    start = d.iloc[0]
    change_pct = (latest - prev) / prev * 100
    total_return = (latest - start) / start * 100
    return latest, change_pct, total_return

cols = st.columns(len(selected_commodities))
for i, c in enumerate(selected_commodities):
    val, chg, ret = get_kpi(c)
    if val is None:
        continue
    chg_class = "positive" if chg >= 0 else "negative"
    chg_arrow = "▲" if chg >= 0 else "▼"
    ret_class = "positive" if ret >= 0 else "negative"
    cols[i].markdown(f"""
    <div class='metric-card'>
        <div class='metric-label'>{ICONS[c]} {LABELS[c]}</div>
        <div class='metric-value'>{val:,.1f}</div>
        <div style='font-size:11px;color:#8892A4;margin-bottom:4px'>{UNITS[c]}</div>
        <div class='metric-change {chg_class}'>{chg_arrow} {abs(chg):.1f}% MoM</div>
        <div class='metric-change {ret_class}' style='font-size:12px'>Period return: {ret:+.1f}%</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  MAIN PRICE CHART
# ─────────────────────────────────────────────
st.markdown("<div class='section-title'>📈 Price History</div>", unsafe_allow_html=True)

fig = go.Figure()

for c in selected_commodities:
    y = dff[c]
    if normalize:
        y = y / y.iloc[0] * 100
    fig.add_trace(go.Scatter(
        x=dff["Date"], y=y, name=LABELS[c],
        line=dict(color=COLORS[c], width=2),
        hovertemplate=f"<b>{LABELS[c]}</b>: %{{y:,.2f}}<extra></extra>",
    ))

fig.update_layout(
    **PLOTLY_LAYOUT,
    height=400,
    legend=dict(bgcolor="rgba(0,0,0,0)", orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0),
    yaxis_title="Indexed to 100" if normalize else "Price",
)

# Add event annotations
events = [
    ("2020-03-01", "COVID-19 Crash", "#E05C5C"),
    ("2021-05-01", "Copper Peak", "#D4845A"),
    ("2022-03-01", "Russia-Ukraine", "#E05C5C"),
    ("2022-08-01", "Energy Crisis", "#4CAF82"),
    ("2020-08-01", "Gold ATH", "#C9A84C"),
]
for ev_date, ev_label, ev_color in events:
    ev_dt = pd.to_datetime(ev_date)
    if dff["Date"].min() <= ev_dt <= dff["Date"].max():
        fig.add_vline(
            x=ev_dt, line=dict(color=ev_color, width=1, dash="dot"),
            annotation_text=ev_label,
            annotation_font=dict(size=10, color=ev_color),
            annotation_position="top right",
        )

st.plotly_chart(fig, use_container_width=True)

# ─────────────────────────────────────────────
#  ROW 2: CORRELATION + RETURNS
# ─────────────────────────────────────────────
col1, col2 = st.columns(2)

with col1:
    st.markdown("<div class='section-title'>🔗 Correlation Matrix</div>", unsafe_allow_html=True)
    price_df = dff[selected_commodities].rename(columns=LABELS)
    corr = price_df.corr()
    fig_corr = px.imshow(
        corr, text_auto=".2f", color_continuous_scale="RdYlGn",
        zmin=-1, zmax=1, aspect="auto",
    )
    fig_corr.update_layout(**PLOTLY_LAYOUT, height=340, coloraxis_colorbar=dict(tickfont=dict(color="#8892A4")))
    fig_corr.update_traces(textfont=dict(size=12, color="white"))
    st.plotly_chart(fig_corr, use_container_width=True)

with col2:
    st.markdown("<div class='section-title'>📊 Annual Returns (%)</div>", unsafe_allow_html=True)
    years = sorted(dff["Date"].dt.year.unique())
    annual_rows = []
    for yr in years:
        yr_df = dff[dff["Date"].dt.year == yr]
        for c in selected_commodities:
            vals = yr_df[c].dropna()
            if len(vals) >= 2:
                ret = (vals.iloc[-1] - vals.iloc[0]) / vals.iloc[0] * 100
                annual_rows.append({"Year": str(yr), "Commodity": LABELS[c], "Return": round(ret, 1)})

    annual_df = pd.DataFrame(annual_rows)
    fig_bar = px.bar(
        annual_df, x="Year", y="Return", color="Commodity",
        barmode="group",
        color_discrete_map={LABELS[c]: COLORS[c] for c in selected_commodities},
    )
    fig_bar.update_layout(**PLOTLY_LAYOUT, height=340,
        legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(size=11)),
        yaxis_title="Return (%)"
    )
    fig_bar.add_hline(y=0, line=dict(color="#444", width=1))
    st.plotly_chart(fig_bar, use_container_width=True)

# ─────────────────────────────────────────────
#  ROW 3: VOLATILITY + VOLUME
# ─────────────────────────────────────────────
col3, col4 = st.columns(2)

with col3:
    st.markdown("<div class='section-title'>📉 30-Day Rolling Volatility</div>", unsafe_allow_html=True)
    fig_vol = go.Figure()
    for c in selected_commodities:
        monthly_ret = dff[c].pct_change()
        roll_vol = monthly_ret.rolling(3).std() * np.sqrt(12) * 100
        fig_vol.add_trace(go.Scatter(
            x=dff["Date"], y=roll_vol, name=LABELS[c],
            line=dict(color=COLORS[c], width=1.5),
            hovertemplate=f"<b>{LABELS[c]}</b>: %{{y:.1f}}%<extra></extra>",
        ))
    fig_vol.update_layout(**PLOTLY_LAYOUT, height=320,
        yaxis_title="Annualized Volatility (%)",
        legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(size=10)),
    )
    st.plotly_chart(fig_vol, use_container_width=True)

with col4:
    st.markdown("<div class='section-title'>📦 Average Monthly Trading Volume</div>", unsafe_allow_html=True)
    vol_data = []
    for c in selected_commodities:
        avg_vol = dff[f"{c}_Volume"].mean()
        vol_data.append({"Commodity": LABELS[c], "Volume (000 contracts)": round(avg_vol)})
    vol_df = pd.DataFrame(vol_data).sort_values("Volume (000 contracts)", ascending=True)
    fig_h = px.bar(
        vol_df, x="Volume (000 contracts)", y="Commodity",
        orientation="h",
        color="Commodity",
        color_discrete_map={LABELS[c]: COLORS[c] for c in selected_commodities},
    )
    fig_h.update_layout(**PLOTLY_LAYOUT, height=320, showlegend=False, yaxis_title="")
    st.plotly_chart(fig_h, use_container_width=True)

# ─────────────────────────────────────────────
#  STATISTICAL SUMMARY TABLE
# ─────────────────────────────────────────────
st.markdown("<div class='section-title'>📋 Statistical Summary</div>", unsafe_allow_html=True)

summary_rows = []
for c in selected_commodities:
    vals = dff[c].dropna()
    returns = vals.pct_change().dropna()
    summary_rows.append({
        "Commodity": f"{ICONS[c]} {LABELS[c]}",
        "Unit": UNITS[c],
        "Min": f"{vals.min():,.2f}",
        "Max": f"{vals.max():,.2f}",
        "Mean": f"{vals.mean():,.2f}",
        "Std Dev": f"{vals.std():,.2f}",
        "Avg Monthly Return": f"{returns.mean()*100:+.2f}%",
        "Annualized Vol": f"{returns.std()*np.sqrt(12)*100:.1f}%",
    })

summary_df = pd.DataFrame(summary_rows)
st.dataframe(
    summary_df,
    use_container_width=True,
    hide_index=True,
)

# ─────────────────────────────────────────────
#  KEY INSIGHTS
# ─────────────────────────────────────────────
st.markdown("<div class='section-title'>💡 Key Insights & Stakeholder Recommendations</div>", unsafe_allow_html=True)

insights = [
    ("🛡️ Gold as a Safe Haven",
     "Gold demonstrated its classic safe-haven property during the COVID-19 crash of March 2020, recovering quickly and reaching an all-time high of ~$2,050/oz by August 2020 while other commodities remained suppressed. Investors seeking capital preservation should maintain a 10–15% allocation to gold."),
    ("⚡ Energy Volatility is a Strategic Risk",
     "Crude Oil (WTI) and Natural Gas exhibited the highest volatility across the period, driven by the April 2020 demand collapse and the 2022 European energy crisis. Companies with energy-intensive operations should actively hedge these exposures using futures or options."),
    ("🔗 Industrial Metals Move Together",
     "Copper and Oil show a strong positive correlation (>0.75), reflecting their shared sensitivity to global economic growth and industrial demand. This co-movement limits diversification benefits when holding both simultaneously."),
    ("🏭 Copper as an Economic Barometer",
     "Copper's surge to $4.75/lb in May 2021 signaled the post-pandemic industrial recovery months before GDP figures confirmed it, validating its use as a leading economic indicator. Analysts can use copper price trends to anticipate economic turning points."),
    ("🌐 Diversification Still Holds",
     "Despite some correlations, Natural Gas and Gold remain relatively uncorrelated to industrial metals, providing genuine diversification. A blended commodities basket (weighted toward gold and gas) historically reduces portfolio drawdown compared to holding a single commodity."),
]

for title, body in insights:
    st.markdown(f"""
    <div class='insight-box'>
        <strong style='color:#C9A84C;'>{title}</strong><br>
        {body}
    </div>
    """, unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  FOOTER
# ─────────────────────────────────────────────
st.markdown("---")
st.markdown("""
<div style='text-align:center;color:#8892A4;font-size:12px;padding:12px 0'>
    Global Commodities Dashboard · Built with Python & Streamlit · Data: Simulated (2020–2024) based on real market events<br>
    Submitted for Tarmeez Capital Data Analyst Assessment · 2026
</div>
""", unsafe_allow_html=True)
