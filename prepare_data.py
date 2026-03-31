import pandas as pd

# Load your original dataset
df = pd.read_csv("train.csv")

# ✅ Keep only 4 columns
df = df[["Order Date", "Sales", "Category", "Region"]]

# ✅ Convert date
df["Order Date"] = pd.to_datetime(df["Order Date"], dayfirst=True)

# ✅ Take only 500 rows
df = df.head(500)

# ✅ Save new file
df.to_csv("sales_500.csv", index=False)

print("✅ Clean dataset ready: sales_500.csv")