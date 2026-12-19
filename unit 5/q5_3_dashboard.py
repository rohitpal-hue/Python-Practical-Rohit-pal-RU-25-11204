# Name: Rohit Pal
# Roll No: RU-25-11204
# Unit: 5
# Question: 5.3

"""Executive Business Analytics Dashboard"""
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")            # remove this line if you want plt.show() windows
import matplotlib.pyplot as plt

rng = np.random.default_rng(11)
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
revenue = np.round(rng.uniform(80, 160, 12) * 1000, -2)
expenses = np.round(revenue * rng.uniform(0.55, 0.8, 12), -2)
ad_spend = np.round(rng.uniform(5, 20, 12) * 1000, -2)
profit = revenue - expenses + ad_spend * 0.5 + rng.normal(0, 2000, 12)
df = pd.DataFrame({"Month": months, "Revenue": revenue, "Expenses": expenses,
                   "Profit": profit, "AdSpend": ad_spend})
categories = {"Electronics": 420000, "Clothing": 310000, "Grocery": 280000, "Home": 190000, "Sports": 150000}
order_values = rng.gamma(shape=3, scale=40, size=400)
print(df.round(0))

plt.style.use("seaborn-v0_8-whitegrid")
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fmt = lambda x, _: f"{x/1000:.0f}K"
from matplotlib.ticker import FuncFormatter

ax = axes[0, 0]
ax.plot(df["Month"], df["Revenue"], marker="o", color="#2980b9", label="Revenue")
ax.plot(df["Month"], df["Expenses"], marker="s", color="#c0392b", linestyle="--", label="Expenses")
ax.set(title="Monthly Revenue vs Expenses", xlabel="Month", ylabel="Amount")
ax.yaxis.set_major_formatter(FuncFormatter(fmt))
ax.legend()

ax = axes[0, 1]
sc = ax.scatter(df["AdSpend"], df["Profit"], c=df["Revenue"], cmap="viridis", s=90, edgecolor="k", label="Month")
m, c = np.polyfit(df["AdSpend"], df["Profit"], 1)
xs = np.linspace(df["AdSpend"].min(), df["AdSpend"].max(), 50)
ax.plot(xs, m * xs + c, color="orange", label="Trend")
ax.set(title="Ad Spend vs Profit", xlabel="Ad Spend", ylabel="Profit")
ax.xaxis.set_major_formatter(FuncFormatter(fmt)); ax.yaxis.set_major_formatter(FuncFormatter(fmt))
fig.colorbar(sc, ax=ax, label="Revenue")
ax.legend()

ax = axes[1, 0]
bars = ax.bar(categories.keys(), categories.values(), color=plt.cm.Set2.colors[:5], label="Sales")
ax.bar_label(bars, labels=[f"{v/1000:.0f}K" for v in categories.values()])
ax.set(title="Category-wise Sales", xlabel="Category", ylabel="Sales")
ax.yaxis.set_major_formatter(FuncFormatter(fmt))
ax.legend()

ax = axes[1, 1]
ax.hist(order_values, bins=20, color="#16a085", edgecolor="white", label="Orders")
ax.axvline(order_values.mean(), color="red", linestyle="--", label=f"Mean = {order_values.mean():.0f}")
ax.set(title="Order Value Distribution", xlabel="Order Value", ylabel="Frequency")
ax.legend()

fig.suptitle("Executive Business Analytics Dashboard - 2026", fontsize=18, fontweight="bold")
fig.tight_layout(rect=[0, 0, 1, 0.96])
fig.savefig("dashboard.png", dpi=200)
print("Saved dashboard.png")
