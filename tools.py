import pandas as pd

# ✅ Load CSV
def load_data(file):
    df = pd.read_csv(file)

    df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")
    df = df.dropna(subset=["Order Date", "Sales"])

    return df


# ✅ Trend Analysis
def analyze_trend(df):
    df = df.sort_values("Order Date")

    first = df["Sales"].iloc[0]
    last = df["Sales"].iloc[-1]

    if last > first:
        return "Increasing 📈"
    else:
        return "Decreasing 📉"


# ✅ Insight
def generate_insight(trend):
    return f"Sales trend is {trend}"