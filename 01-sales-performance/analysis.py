import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv("sales.csv",parse_dates=["order_date"])
assert df["order_id"].is_unique
assert df[["quantity","unit_price"]].notna().all().all()
df["revenue"]=df["quantity"]*df["unit_price"]
print("Rows:",len(df),"Revenue:",round(df["revenue"].sum(),2))
print(df.groupby("category")["revenue"].sum().sort_values(ascending=False))
monthly=df.groupby(df["order_date"].dt.to_period("M"))["revenue"].sum()
monthly.plot(kind="line",marker="o",title="Monthly Revenue — Synthetic Sample")
plt.ylabel("Revenue");plt.tight_layout();plt.savefig("monthly_revenue.png",dpi=150)
