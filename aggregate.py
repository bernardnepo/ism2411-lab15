# ISM2411 - Lab 15
# Bernard N. Bezerra

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load
df = pd.read_csv("data/clean_sales.csv")

print(df.head())
print(df.shape)
print(df.columns.tolist())

# Exercise 1

region_revenue = df.groupby("region")["revenue"].sum().reset_index()
region_revenue = region_revenue.sort_values("revenue", ascending=False)

print(region_revenue)

plt.bar(region_revenue["region"], region_revenue["revenue"], color="steelblue")
plt.title("Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

# Finding: South generated the highest revenue at $605,454.95.

# Exercise 2

df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month

monthly_revenue = df.groupby("month")["revenue"].sum()

print(monthly_revenue)
print("Peak month:", monthly_revenue.idxmax())
print("Average revenue:", monthly_revenue.mean())
print("Percentage above average:",
      (monthly_revenue.max() / monthly_revenue.mean() - 1) * 100)

plt.plot(monthly_revenue.index, monthly_revenue.values, marker="o")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13))
plt.savefig("charts/q2_monthly_trend.png")
plt.close()

# Finding: December generated the highest revenue at $199,684.11,
# which was 26.48% above the monthly average.

# Exercise 3

print("Mean order size:", df["revenue"].mean())
print("Median order size:", df["revenue"].median())

plt.hist(df["revenue"], bins=20, color="steelblue")
plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Frequency")
plt.savefig("charts/q3_order_distribution.png")
plt.close()

# Finding: The mean order size was $409.32 and the median was $144.99.
# The distribution is likely right-skewed.
# The median better represents a typical order because larger
# orders coud distort the mean

# Exercise 4
# Business question: Which product category generates the most revenue?
# A bar chart makes it easier to compare revenue across product categories.

category_revenue = df.groupby("product_category")["revenue"].sum().reset_index()
category_revenue = category_revenue.sort_values("revenue", ascending=False)

print(category_revenue)

plt.bar(category_revenue["product_category"], category_revenue["revenue"], color="steelblue")
plt.title("Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Revenue ($)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.close()

# Finding: Electronics generated the most revenue at $622,376.87

# Exercise 5
sns.barplot(data=region_revenue, x="region", y="revenue", color="steelblue")
plt.title("Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

# Seaborn allows me to use column names directly from the DataFrame
# Matplotlib requires me to pass the x and y values separately

# Exercise 6 

region_summary = df.groupby("region")["revenue"].agg(["sum", "count"])

region_summary["average_order_value"] = region_summary["sum"] / region_summary["count"]

print(region_summary)

print("Most orders:", region_summary["count"].idxmax())
print("Highest average order value:", region_summary["average_order_value"].idxmax())

# Finding: South had the most orders with 1,465.
# North had the highest average order value at $454.00.

# Self-Assessment

# 1. The charts have clear titles and labels.
# The bar charts make comparisons easier and the line
# chart shows how revenue changes throughout the year.

# 2. South generated $605,454.95 in revenue, which was
# 28.61% above the average regional revenue.
# December generated $199,684.11, which was 26.48%
# above the monthly average.
# The average order size was $409.32, while the
# median was $144.99.

# 3. I think the most challenging part was organizing the data
# and determining which chart was appropriate for
# each business question.