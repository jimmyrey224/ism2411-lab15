# ISM 2411 - Lab 15: Aggregate & Chart - Capstone Warm-up
#
# Self-Assessment 1: If someone saw each chart for 10 seconds, could they state the key finding, and if not what needs to change? Yes for Q1 and Q4 because they are sorted bar charts with clear titles, so the biggest bar is the answer; Q2 needed all 12 months on the x-axis and markers so the peak month is easy to spot, and Q3 needed the mean and median printed next to it because a histogram alone does not say which number to report.
# Self-Assessment 2: Write each required chart's finding as a number with context. Q1: [paste the Q1 FINDING sentence] Q2: [paste the Q2 FINDING sentence] Q3: [paste the Q3 FINDING sentence]
# Self-Assessment 3: What felt difficult or unclear? Keeping the month as a number instead of a month name was tricky, because names sort alphabetically and put the trend line in the wrong order until I switched to .dt.month, and I also had to remember to call plt.savefig() before plt.show() or the saved PNG comes out blank.

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the cleaned data from Lab 14 (parse_dates turns order_date back into dates)
df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
print(df.head())

# Numeric month (1-12) so the months sort in calendar order, not alphabetically
df["month"] = df["order_date"].dt.month


# =====================================================================
# Exercise 1 - Q1: Which region drives the most revenue?
# =====================================================================
by_region_rev = df.groupby("region")["revenue"].sum().reset_index()
by_region_rev = by_region_rev.sort_values("revenue", ascending=False)
print(by_region_rev)

plt.figure(figsize=(8, 5))
plt.bar(by_region_rev["region"], by_region_rev["revenue"], color="#fbbf24")
plt.title("Total Revenue by Region", fontsize=14, fontweight="bold")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150)
plt.show()

top = by_region_rev.iloc[0]
avg_region = by_region_rev["revenue"].mean()
pct_above = (top["revenue"] - avg_region) / avg_region * 100
print(f"FINDING Q1: {top['region']} drove ${top['revenue']:,.0f} in revenue, "
      f"the most of any region and {pct_above:.1f}% above the regional average.")


# =====================================================================
# Exercise 2 - Q2: How does revenue trend by month?
# =====================================================================
monthly = df.groupby("month")["revenue"].sum().reset_index()

plt.figure(figsize=(10, 5))
plt.plot(monthly["month"], monthly["revenue"], marker="o", linewidth=2, color="#60a5fa")
plt.title("Monthly Revenue Trend", fontsize=14, fontweight="bold")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png", dpi=150)
plt.show()

peak = monthly.loc[monthly["revenue"].idxmax()]
avg_month = monthly["revenue"].mean()
peak_pct = (peak["revenue"] - avg_month) / avg_month * 100
print(f"FINDING Q2: Month {int(peak['month'])} was the peak month with "
      f"${peak['revenue']:,.0f} in revenue, {peak_pct:.1f}% above the monthly average.")


# =====================================================================
# Exercise 3 + Exercise 5 - Q3: What does the order size distribution look like?
# (Seaborn version - Exercise 5 replaces the matplotlib plt.hist() with sns.histplot)
# =====================================================================
plt.figure(figsize=(8, 5))
sns.histplot(df["revenue"], bins=20, kde=True, color="#34d399")
plt.title("Order Size Distribution", fontsize=14, fontweight="bold")
plt.xlabel("Revenue per Order ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150)
plt.show()

median_order = df["revenue"].median()
mean_order = df["revenue"].mean()
print(f"Median order: ${median_order:,.2f}")
print(f"Mean order:   ${mean_order:,.2f}")

if mean_order > median_order * 1.05:
    shape = "right-skewed"
elif mean_order < median_order * 0.95:
    shape = "left-skewed"
else:
    shape = "approximately symmetric"
print(f"FINDING Q3: The distribution is {shape} (mean ${mean_order:,.2f} vs "
      f"median ${median_order:,.2f}). For a skewed distribution the median is the "
      f"better 'typical order' because a few very large orders pull the mean up.")

# Exercise 5 - Seaborn vs. matplotlib:
# sns.histplot() needed the same number of lines as plt.hist(), but with
# kde=True it also draws a smooth density curve over the bars, which makes
# the shape of the distribution (and its long right tail) easier to see
# without any extra code.


# =====================================================================
# Exercise 4 - Q4 (my own question): Which product categories bring in
# the most revenue?
# =====================================================================
# Chart choice: a horizontal bar chart, because this compares discrete
# categories (bar = compare categories), and horizontal bars keep long
# category names readable. Sorting puts the biggest category first so a
# manager can see where to focus inventory and marketing at a glance.
by_category = df.groupby("product_category")["revenue"].sum().reset_index()
by_category = by_category.sort_values("revenue", ascending=True)

plt.figure(figsize=(9, 5))
plt.barh(by_category["product_category"], by_category["revenue"], color="#a78bfa")
plt.title("Total Revenue by Product Category", fontsize=14, fontweight="bold")
plt.xlabel("Revenue ($)")
plt.ylabel("Product Category")
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=150)
plt.show()

top_cat = by_category.iloc[-1]
share = top_cat["revenue"] / by_category["revenue"].sum() * 100
print(f"FINDING Q4: {top_cat['product_category']} is the top category with "
      f"${top_cat['revenue']:,.0f}, {share:.1f}% of all revenue.")


# =====================================================================
# Exercise 6 - Multiple aggregations
# =====================================================================
by_region = df.groupby("region").agg({"revenue": "sum", "order_id": "count"}).reset_index()
by_region = by_region.rename(columns={"order_id": "order_count"})
by_region["aov"] = by_region["revenue"] / by_region["order_count"]
print(by_region.sort_values("aov", ascending=False))

most_orders = by_region.loc[by_region["order_count"].idxmax()]
best_aov = by_region.loc[by_region["aov"].idxmax()]
print(f"Most orders: {most_orders['region']} ({most_orders['order_count']} orders)")
print(f"Highest average order value: {best_aov['region']} (${best_aov['aov']:,.2f})")

# Answers (fill in from the two lines printed above):
# Most orders: [REGION] with [N] orders.
# Highest average order value: [REGION] at $[AOV] per order.
