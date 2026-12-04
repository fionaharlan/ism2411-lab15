# assessment questions
# 1. Yes, I think someone who has never looked at the dataset could state the key finding. I showed my roommate (a nursing major) and she understood what each chart was showing
# 2. added quantitative findings to each exercise
# 3. Labeling the charts on their axes and adding a title was a little difficult to make sure they made sense, but I slowly figured it out.


import matplotlib.pyplot as plt
import pandas as pd

# exercise 1

# Q1: Revenue by Region
# Business Question: Which sales region generates the highest total revenue?

df = pd.read_csv("data/clean_sales.csv")

region_rev = (
    df.groupby("region")["revenue"]
    .sum()
    .reset_index()
    .sort_values(by="revenue", ascending=False)
)

plt.figure(figsize=(8, 5))
plt.bar(region_rev["region"], region_rev["revenue"], color="steelblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()

plt.savefig("charts/q1_revenue_by_region.png")
plt.show()

print(region_rev)

# The top region by revenue is the South, with a revenue at $610185.68

# exercise 2

# Q2: Monthly Revenue Trend
# Business Question: How does total monthly revenue trend across the year, and which month peaks?

df["order_date"] = pd.to_datetime(df["order_date"])

df["month"] = df["order_date"].dt.month
monthly_rev = df.groupby("month")["revenue"].sum().reset_index()

plt.figure(figsize=(8, 5))
plt.plot(
    monthly_rev["month"],
    monthly_rev["revenue"],
    marker="o",
    color="steelblue",
    linewidth=2,
)
plt.xticks(range(1, 13))
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()

plt.savefig("charts/q2_monthly_trend.png")
plt.show()

avg_rev = monthly_rev["revenue"].mean()
peak_row = monthly_rev.loc[monthly_rev["revenue"].idxmax()]
pct_above = ((peak_row["revenue"] - avg_rev) / avg_rev) * 100
print(f"Peak Month: {int(peak_row['month'])} (${peak_row['revenue']:,.2f})")
print(f"Percent Above Average: {pct_above:.1f}%")

# December had the highest revenue at $200429.03, with a 25.9% revenue aboth the monthly average

# exercise 3

# Q3: Order Size Distribution
# Business Question: How are individual order revenues distributed, and what is a typical order size?

plt.figure(figsize=(8, 5))
plt.hist(df["revenue"], bins=20, color="steelblue", edgecolor="black")
plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Frequency (Number of Orders)")
plt.tight_layout()

plt.savefig("charts/q3_order_distribution.png")
plt.show()

mean_val = df["revenue"].mean()
median_val = df["revenue"].median()
print(f"Mean Order Size: ${mean_val:,.2f}")
print(f"Median Order Size: ${median_val:,.2f}")

# The distribution is right skewed, with a mean order size of $412.76 and a median order size of $145, which means a business analyst should rely on the median since a large outlier causes the mean to shoot upward.

# exercise 4

# Q4: Revenue by Product Category
# Business Question: Which product category generates the highest total revenue?
# Justification: A horizontal bar chart should be used for comparing revenue across distinct categories while keeping category names easy to read without overlapping labels

cat_rev = (
    df.groupby("product_category")["revenue"]
    .sum()
    .reset_index()
    .sort_values(by="revenue", ascending=True)
)

plt.figure(figsize=(8, 5))
plt.barh(cat_rev["product_category"], cat_rev["revenue"], color="teal")
plt.title("Total Revenue by Product Category")
plt.xlabel("Total Revenue ($)")
plt.ylabel("Product Category")
plt.tight_layout()

plt.savefig("charts/q4_custom.png")
plt.show()

print(cat_rev.sort_values(by="revenue", ascending=False))

# Electronics produce the highest total revenue at $627982.77

# exercise 5

import seaborn as sns

plt.figure(figsize=(8, 5))
sns.barplot(data=region_rev, x="region", y="revenue", palette="Blues_d", hue="region", legend=False)
plt.title("Total Revenue by Region (Seaborn)")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()

plt.savefig("charts/q1_revenue_by_region.png")
plt.show()

# Compared to matplotlib's plt.bar(), Seaborn's sns.barplot accepts the DataFrame directly thru the `data` parameter and automatically applies cleaner colors and default styling without manually extracting different x and y Series.

# exercise 6

region_summary = (
    df.groupby("region")
    .agg(total_revenue=("revenue", "sum"), order_count=("revenue", "count"))
    .reset_index()
)

region_summary["avg_order_value"] = (
    region_summary["total_revenue"] / region_summary["order_count"]
)

print(region_summary.to_string(index=False))

print(region_summary)

# Most orders: South had the highest order count, at 1465 orders
# Highest average order value: North had the highest average order value, at $459.07
