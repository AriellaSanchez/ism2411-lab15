#self assessment questions: 
# 1. Yes, someone could understand each chart in 10 seconds because they all have titles and labeled axes. The Q3 histogram could be better if it showed the median and mean on the chart.
# 2. Q1: South made $605,454.95, which is 28.6% above the average region. Q2: December was the peak month at $199,684.11, which is 26.5% above the monthly average. Q3: The median order was $144.99 and the mean was $409.32, so the data is right-skewed and the median is better for a typical order.
# 3. The hardest part was figuring out the code, especially how to group the data and turn the results into charts. Comparing my code to my professor's example helped me understand it.

import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

os.makedirs("charts", exist_ok=True)

df = pd.read_csv("data/clean_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month

#Exercise 1
by_region = df.groupby("region")["revenue"].sum().reset_index()
by_region = by_region.sort_values("revenue", ascending=False)

plt.figure(figsize=(10, 5))
plt.bar(by_region["region"], by_region["revenue"], color="#60a5fa")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150)
plt.show()

print(by_region)
# Q1: South was the top region with $605,454.95 in revenue, 28.6% above the average region

#Exercise 2
monthly = df.groupby("month")["revenue"].sum().reset_index()

plt.figure(figsize=(10, 5))
plt.plot(monthly["month"], monthly["revenue"], marker="o", linewidth=2, color="#60a5fa")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png", dpi=150)
plt.show()

peak = monthly.loc[monthly["revenue"].idxmax()]
avg = monthly["revenue"].mean()
print(peak["month"], peak["revenue"], (peak["revenue"] / avg - 1) * 100)
# Q2: Month 12 (December) was the peak at $199,684.11, 26.5% above the monthly average.

#Exercise 3
plt.figure(figsize=(10, 5))
plt.hist(df["revenue"], bins=20, color="#60a5fa", edgecolor="white")
plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150)
plt.show()

print("Median:", df["revenue"].median())
print("Mean:", df["revenue"].mean())
# Q3: The distribution is right-skewed (mean $409.32 > median $144.99), so an analyst should use the median for a typical order because a few large orders pull the mean up.

#Exercsie 4
# Chart choice: a bar chart compares categories, and averages avoid being skewed by regions that simply have more orders.
avg_order = df.groupby("region")["revenue"].mean().reset_index()
avg_order = avg_order.sort_values("revenue", ascending=False)

plt.figure(figsize=(10, 5))
plt.bar(avg_order["region"], avg_order["revenue"], color="#60a5fa")
plt.title("Average Order Value by Region")
plt.xlabel("Region")
plt.ylabel("Average Order ($)")
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=150)
plt.show()

#Exercise 5
plt.figure(figsize=(10, 5))
sns.barplot(data=by_region, x="region", y="revenue", color="#60a5fa")
plt.title("Total Revenue by Region (Seaborn)")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q5_seaborn.png", dpi=150)
plt.show()
# Difference: Seaborn took one line with data=, x=, y= instead of passing columns separately, and the default styling looked cleaner.

#Exercise 6
summary = df.groupby("region")["revenue"].agg(["sum", "count"]).reset_index()
summary["avg_order_value"] = summary["sum"] / summary["count"]
print(summary)
# Q6: South has the most orders (1,465). North has the highest average order value(453.996).