import pandas as pd
import numpy as np

np.random.seed(42)

dates = pd.date_range(start="2020-01-01", end="2024-12-31", freq="MS")

# Base prices (realistic starting points)
base = {
    "Gold":        1520,
    "Silver":      17.5,
    "Oil_WTI":     58.0,
    "Copper":      2.85,
    "Platinum":    960,
    "Natural_Gas": 2.20,
}

# Annual drift and volatility
drift = {
    "Gold":        0.008,
    "Silver":      0.007,
    "Oil_WTI":     0.005,
    "Copper":      0.009,
    "Platinum":    0.003,
    "Natural_Gas": 0.002,
}

vol = {
    "Gold":        0.035,
    "Silver":      0.060,
    "Oil_WTI":     0.090,
    "Copper":      0.055,
    "Platinum":    0.045,
    "Natural_Gas": 0.100,
}

# COVID crash impact (March 2020) and recovery
covid_shock = {
    "Gold":        [1, 0.97, 0.95, 1.05, 1.08, 1.12],  # safe haven, rose
    "Silver":      [1, 0.90, 0.80, 0.90, 0.95, 1.05],
    "Oil_WTI":     [1, 0.85, 0.35, 0.45, 0.55, 0.65],
    "Copper":      [1, 0.92, 0.85, 0.90, 0.95, 1.00],
    "Platinum":    [1, 0.88, 0.75, 0.82, 0.88, 0.92],
    "Natural_Gas": [1, 0.95, 0.90, 0.88, 0.85, 0.90],
}

rows = []
prices = {k: base[k] for k in base}

for i, date in enumerate(dates):
    row = {"Date": date}
    for commodity in base:
        if i < 6:
            # Apply COVID shock pattern
            prices[commodity] = base[commodity] * covid_shock[commodity][i]
        else:
            ret = drift[commodity] + vol[commodity] * np.random.randn()
            prices[commodity] *= (1 + ret)

        # Add some well-known spikes
        if commodity == "Oil_WTI" and date.year == 2022 and date.month in [3, 4]:
            prices[commodity] *= 1.15  # Russia-Ukraine war spike
        if commodity == "Gold" and date.year == 2020 and date.month == 8:
            prices[commodity] = 2050  # All-time high Aug 2020
        if commodity == "Natural_Gas" and date.year == 2022 and date.month == 8:
            prices[commodity] *= 1.30  # European energy crisis
        if commodity == "Copper" and date.year == 2021 and date.month == 5:
            prices[commodity] = 4.75  # Supply squeeze

        row[commodity] = round(prices[commodity], 2)

    rows.append(row)

df = pd.DataFrame(rows)

# Add volume (in thousands of contracts)
for commodity in base:
    df[f"{commodity}_Volume"] = (np.abs(np.random.normal(500, 150, len(df)))).astype(int)

# Add units column as reference
units = {
    "Gold": "USD/oz",
    "Silver": "USD/oz",
    "Oil_WTI": "USD/bbl",
    "Copper": "USD/lb",
    "Platinum": "USD/oz",
    "Natural_Gas": "USD/MMBtu",
}

df.to_csv("commodities_data.csv", index=False)

# Save units reference
units_df = pd.DataFrame(list(units.items()), columns=["Commodity", "Unit"])
units_df.to_csv("commodities_units.csv", index=False)

print("Data generated!")
print(df.tail())
