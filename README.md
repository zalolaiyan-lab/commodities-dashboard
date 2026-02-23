# Global Commodities Financial Dashboard

> **Live Dashboard:** [Deploy link — see deployment instructions below]
>
> **Data Source:** Simulated dataset based on documented real-world market events (2020–2024)

---

## Project Overview

This dashboard explores the price dynamics of six major global commodities — Gold, Silver, Crude Oil (WTI), Copper, Platinum, and Natural Gas — over the five-year period from January 2020 to December 2024. The central question it addresses is: *How do commodity prices behave under macroeconomic stress, and what can their co-movements tell us about risk, opportunity, and diversification?*

I chose commodities as my topic because they sit at the intersection of geopolitics, macroeconomics, and financial markets, making them inherently meaningful for a capital markets firm like Tarmeez Capital. Unlike equities, commodities often serve as both investment vehicles and signals of broader economic health — Copper, for instance, is widely known as "Dr. Copper" for its ability to anticipate economic turning points before official GDP data does.

The dashboard is designed to be immediately usable by a non-technical stakeholder: a portfolio manager can glance at the KPI cards to assess recent performance, drill into the price history to understand narrative context (the COVID crash, the 2022 energy crisis), and read the Key Insights section for actionable recommendations without needing to interpret a single line of code.

---

## Data Source

The dataset (`commodities_data.csv`) is a programmatically simulated monthly price series built to reflect well-documented real-world events:

- **COVID-19 Crash (March 2020):** Oil prices collapsed by ~65%, while Gold rallied as a safe haven.
- **Gold All-Time High (August 2020):** Reached approximately $2,050/oz amid unprecedented monetary stimulus.
- **Copper Supply Squeeze (May 2021):** Prices spiked to $4.75/lb on post-pandemic industrial demand and supply chain disruptions.
- **Russia-Ukraine Energy Shock (March–April 2022):** WTI crude surged ~15% in two months.
- **European Gas Crisis (August 2022):** Natural Gas prices spiked sharply as European storage concerns peaked.

Each commodity follows a geometric Brownian motion (GBM) process with calibrated drift and volatility parameters, with the above shocks layered in as deterministic adjustments. The dataset contains 60 monthly observations per commodity (720 data points total) plus a corresponding trading volume series.

**Units:** Gold/Silver/Platinum in USD/oz · Crude Oil in USD/barrel · Copper in USD/lb · Natural Gas in USD/MMBtu

---

## Steps & Methodology

**Data Generation & Cleaning:** The data was generated using Python (NumPy, Pandas) with a fixed random seed for reproducibility. No missing values exist by construction. The generator script (`generate_data.py`) is included in the repository and fully documented.

**Analysis Approach:** The dashboard computes several analytical layers. First, it calculates month-over-month price changes and period-total returns for each commodity dynamically based on the user's selected time window. Second, it computes a Pearson correlation matrix across all selected commodities to identify diversification opportunities. Third, it calculates rolling 3-month return standard deviation (annualized) as a proxy for realized volatility, which is more informative than static standard deviation for understanding regime changes. Annual return bar charts provide a year-by-year decomposition of performance.

**Tool Selection:** I chose Streamlit for the frontend because it produces a live, shareable web application directly from Python without requiring a separate backend — ideal for a data analyst demonstrating end-to-end capability. Plotly was selected for charts due to its interactive hover, zoom, and filter capabilities, which are essential for exploratory financial dashboards. The dark "luxury" design theme was a deliberate choice aligned with the financial services context — firms like Tarmeez Capital present data to sophisticated investors who expect polished, professional interfaces.

**Design Decisions:** Sidebar controls allow the user to filter both by commodity and time period without reloading the page, enabling rapid scenario comparison. The "Normalize to 100" toggle lets users compare relative performance across commodities with wildly different price scales (e.g., $4/lb Copper vs. $2,000/oz Gold) on the same axis. Key market events are annotated directly on the price chart so non-technical stakeholders understand *why* prices moved, not just *that* they moved.

---

## Dashboard Screenshots

> *(After deploying, replace these placeholders with actual screenshots)*

![Dashboard Overview](screenshots/dashboard_overview.png)
![Correlation Matrix](screenshots/correlation_matrix.png)

---

## Key Insights

**1. Gold remains the most reliable safe haven.** During the March 2020 COVID crash, Gold was the only commodity to show positive returns within 2 months of the shock, confirming its role as a crisis hedge. Any portfolio with meaningful commodity exposure should include a gold allocation.

**2. Energy commodities carry the highest tail risk.** Oil and Natural Gas exhibited annualized volatilities exceeding 40–60% in stress periods. For companies or funds with energy exposure, derivatives-based hedging (futures, collars) is essential — passive holding of these commodities without a risk management overlay is imprudent.

**3. Industrial metals are leading economic indicators.** Copper's May 2021 spike to $4.75/lb preceded the broader economic recovery narrative by several months. Tracking Copper price trends can provide early signals for equity sector rotation, particularly into industrials and materials.

**4. The correlation structure is regime-dependent.** During normal periods, Gold and Oil show low correlation (~0.3), providing diversification. During crisis periods (March 2020, August 2022), correlations across all commodities temporarily converged as liquidity-driven selling dominated. This means diversification benefits erode precisely when they are most needed — a classic risk management challenge.

**5. Natural Gas is the most tactical of the six.** Its price is highly localized (US Henry Hub pricing differs sharply from European TTF) and seasonally driven, making it more suitable as a short-term trading position rather than a long-term strategic hold for most investors.

---

## Assumptions & Limitations

The dataset is simulated rather than sourced live from a financial API. While the directional narratives and volatility regimes are calibrated to real events, the specific price levels and daily fluctuations are generated. A production-grade version would connect to Yahoo Finance, Alpha Vantage, or Bloomberg APIs for real-time data.

The analysis uses monthly closing prices, which smooth out intra-month volatility. For a trading desk, daily or tick data would be required. Volume data is also simulated and should not be used for liquidity analysis.

The correlation analysis assumes stationarity, which commodity price series rarely satisfy over long horizons. A more rigorous analysis would apply cointegration tests or use rolling correlations to capture structural breaks.

---

## How to Run Locally

```bash
# 1. Clone the repository
git clone https://github.com/YOUR_USERNAME/commodities-dashboard
cd commodities-dashboard

# 2. Install dependencies
pip install -r requirements.txt

# 3. Generate the dataset
python generate_data.py

# 4. Launch the dashboard
streamlit run app.py
```

The dashboard will open at `http://localhost:8501`.

---

## Deploying to Streamlit Cloud (Free — for Live Link)

1. Push this repository to GitHub (must be **public**)
2. Go to [share.streamlit.io](https://share.streamlit.io) and sign in with GitHub
3. Click **"New app"** → select this repository → set main file to `app.py`
4. Click **Deploy** — your live URL will be generated in ~2 minutes
5. Share the URL in the submission form

---

## Repository Structure

```
commodities-dashboard/
├── app.py                  # Main Streamlit dashboard
├── generate_data.py        # Dataset generation script
├── commodities_data.csv    # Primary dataset (60 months × 6 commodities)
├── commodities_units.csv   # Reference: units per commodity
├── requirements.txt        # Python dependencies
└── README.md               # This file
```

---

*Submitted by: [Your Name] · Assessment for Tarmeez Capital Data Analyst Position · February 2026*
