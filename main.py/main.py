import pandas as pd
import matplotlib.pyplot as plt

# ================= LOAD DATASET =================

df = pd.read_csv(
    "data/Sample - Superstore.csv",
    encoding='latin1'
)

# ================= BASIC INFORMATION =================

print("\nFIRST 5 ROWS:\n")
print(df.head())

print("\nCOLUMN NAMES:\n")
print(df.columns)

print("\nDATASET INFO:\n")
print(df.info())

print("\nROWS AND COLUMNS:\n")
print(df.shape())

# ================= DATA CLEANING =================

print("\nMISSING VALUES:\n")
print(df.isnull().sum())

print("\nDUPLICATE ROWS:\n")
print(df.duplicated().sum())

# Remove duplicates
df = df.drop_duplicates()

print("\nDUPLICATES REMOVED SUCCESSFULLY!")

# ================= BASIC KPIs =================

total_sales = df['Sales'].sum()
total_profit = df['Profit'].sum()
average_sales = df['Sales'].mean()

print("\nTOTAL SALES:")
print(total_sales)

print("\nTOTAL PROFIT:")
print(total_profit)

print("\nAVERAGE SALES:")
print(average_sales)

# ================= TOP PRODUCTS ANALYSIS =================

top_products = (
    df.groupby('Sub-Category')['Sales']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTOP 10 PRODUCTS BY SALES:\n")
print(top_products)

# Chart
plt.figure(figsize=(10,5))

top_products.plot(kind='bar')

plt.title("Top 10 Products By Sales")
plt.xlabel("Sub-Category")
plt.ylabel("Sales")

plt.xticks(rotation=45)

plt.savefig("charts/top_products_sales.png")

plt.show()

print("\nTop Products Chart Saved!")

# ================= REGION WISE SALES =================

region_sales = df.groupby('Region')['Sales'].sum()

print("\nREGION WISE SALES:\n")
print(region_sales)

# Pie Chart
plt.figure(figsize=(7,7))

region_sales.plot(
    kind='pie',
    autopct='%1.1f%%'
)

plt.title("Region Wise Sales Distribution")

plt.ylabel("")

plt.savefig("charts/region_sales_pie.png")

plt.show()

print("\nRegion Sales Pie Chart Saved!")

# ================= CATEGORY WISE PROFIT =================

category_profit = df.groupby('Category')['Profit'].sum()

print("\nCATEGORY WISE PROFIT:\n")
print(category_profit)

# Profit Chart
plt.figure(figsize=(8,5))

category_profit.plot(kind='bar')

plt.title("Category Wise Profit")
plt.xlabel("Category")
plt.ylabel("Profit")

plt.xticks(rotation=0)

plt.savefig("charts/category_profit.png")

plt.show()

print("\nCategory Profit Chart Saved!")

# ================= MONTHLY SALES TREND =================

# Convert date
df['Order Date'] = pd.to_datetime(df['Order Date'])

# Extract Month-Year
df['Month_Year'] = df['Order Date'].dt.to_period('M')

# Monthly sales
monthly_sales = df.groupby('Month_Year')['Sales'].sum()

print("\nMONTHLY SALES TREND:\n")
print(monthly_sales)

# Line Chart
plt.figure(figsize=(12,5))

monthly_sales.plot(
    kind='line',
    marker='o'
)

plt.title("Monthly Sales Trend")
plt.xlabel("Month-Year")
plt.ylabel("Sales")

plt.xticks(rotation=45)

plt.savefig("charts/monthly_sales_trend.png")

plt.show()

print("\nMonthly Sales Trend Chart Saved!")

# ================= LOSS MAKING PRODUCTS =================

loss_products = (
    df.groupby('Sub-Category')['Profit']
    .sum()
    .sort_values()
    .head(10)
)

print("\nTOP LOSS MAKING PRODUCTS:\n")
print(loss_products)

# Loss Chart
plt.figure(figsize=(10,5))

loss_products.plot(kind='bar')

plt.title("Top Loss Making Products")
plt.xlabel("Sub-Category")
plt.ylabel("Profit/Loss")

plt.xticks(rotation=45)

plt.savefig("charts/loss_products.png")

plt.show()

print("\nLoss Products Chart Saved!")

# ================= TOP STATES BY SALES =================

top_states = (
    df.groupby('State')['Sales']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTOP 10 STATES BY SALES:\n")
print(top_states)

# Chart
plt.figure(figsize=(12,5))

top_states.plot(kind='bar')

plt.title("Top 10 States By Sales")
plt.xlabel("State")
plt.ylabel("Sales")

plt.xticks(rotation=45)

plt.savefig("charts/top_states_sales.png")

plt.show()

print("\nTop States Sales Chart Saved!")

# ================= KPI DASHBOARD =================

plt.close('all')

# Create dashboard
fig, axes = plt.subplots(2, 2, figsize=(16,10))

# Dashboard Title
fig.suptitle(
    "SUPERSTORE SALES ANALYSIS DASHBOARD",
    fontsize=20,
    fontweight='bold'
)

# ================= KPI PANEL =================

axes[0,0].axis('off')

kpi_text = f"""
TOTAL SALES: {df['Sales'].sum():,.0f}

TOTAL PROFIT: {df['Profit'].sum():,.0f}

TOTAL ORDERS: {df['Order ID'].nunique()}

AVERAGE SALES: {df['Sales'].mean():.2f}
"""

axes[0,0].text(
    0.1,
    0.9,
    kpi_text,
    fontsize=16,
    fontweight='bold',
    verticalalignment='top'
)

# ================= REGION SALES =================

region_sales.plot(
    kind='bar',
    ax=axes[0,1]
)

axes[0,1].set_title("Region Wise Sales")

# ================= MONTHLY SALES =================

monthly_sales.plot(
    kind='line',
    marker='o',
    ax=axes[1,0]
)

axes[1,0].set_title("Monthly Sales Trend")

# ================= LOSS PRODUCTS =================

loss_products.plot(
    kind='bar',
    ax=axes[1,1]
)

axes[1,1].set_title("Loss Making Products")

# Grid
for ax in axes.flat:
    ax.grid(True)

# Rotate labels
axes[1,0].tick_params(axis='x', rotation=45)
axes[1,1].tick_params(axis='x', rotation=45)

# Layout
plt.tight_layout(rect=[0,0,1,0.95])

# Save dashboard
plt.savefig("charts/KPI_Dashboard.png")

# Show dashboard
plt.show()

print("\nKPI DASHBOARD CREATED SUCCESSFULLY!")

# ================= BUSINESS INSIGHTS =================

print("\n========== BUSINESS INSIGHTS ==========\n")

# Best Region
best_region = region_sales.idxmax()
best_region_sales = region_sales.max()

print(f"Best Performing Region: {best_region}")
print(f"Sales: {best_region_sales}\n")

# Best Category
best_category = category_profit.idxmax()
best_category_profit = category_profit.max()

print(f"Most Profitable Category: {best_category}")
print(f"Profit: {best_category_profit}\n")

# Worst Product
worst_product = loss_products.idxmin()
worst_product_loss = loss_products.min()

print(f"Highest Loss Making Product: {worst_product}")
print(f"Loss: {worst_product_loss}\n")

# Best State
best_state = top_states.idxmax()
best_state_sales = top_states.max()

print(f"Top Sales State: {best_state}")
print(f"Sales: {best_state_sales}")

print("\n======================================")