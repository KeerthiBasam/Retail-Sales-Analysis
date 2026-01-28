import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

df=pd.read_csv("sales.csv")
df["order_date"]=pd.to_datetime(df["order_date"],format="%Y-%m-%d")
df["total_sales"]=df["quantity"]*df["unit_price"]

MEAN_TOTAL_SALES = np.mean(df["total_sales"])
MEDIAN_TOTAL_SALES = np.median(df["total_sales"])
STD_TOTAL_SALES = np.std(df["total_sales"])

region_sales = df.groupby("region")["total_sales"].sum()
TOP_REGION=region_sales.idxmax()

category_sales=df.groupby("product_category")["total_sales"].sum()
TOP_CATEGORY =category_sales.idxmax()

TOP_CUSTOMER = df.groupby("customer_id")["total_sales"].sum().idxmax()
monthly_sales = (df.assign(month=df["order_date"].dt.to_period("M").astype(str))
.groupby("month")["total_sales"]
.sum()
)

TOP_MONTH=monthly_sales.idxmax()

print(f"MEAN_TOTAL_SALES = {MEAN_TOTAL_SALES:.2f}")
print(f"MEDIAN_TOTAL_SALES = {MEDIAN_TOTAL_SALES:.2f}")
print(f"STD_TOTAL_SALES = {STD_TOTAL_SALES:.2f}")
print(f"TOP_REGION = {TOP_REGION}")
print(f"TOP_CATEGORY = {TOP_CATEGORY}")
print(f"TOP_CUSTOMER = {TOP_CUSTOMER}")
print(f"TOP_MONTH = {TOP_MONTH}")


os.makedirs("plots", exist_ok=True)

# 1) Monthly Sales (Line)
plt.figure()
plt.plot(monthly_sales.index, monthly_sales.values, label="Total Sales")
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()
plt.savefig("plots/monthly_sales.png")
plt.close()

# 2) Sales by Region (Bar)
plt.figure()
plt.bar(region_sales.index, region_sales.values)
plt.title("Total Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("plots/sales_by_region.png")
plt.close()

# 3) Sales by Category (Bar)
plt.figure()
plt.bar(category_sales.index, category_sales.values)
plt.title("Total Sales by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Sales")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("plots/sales_by_category.png")
plt.close()

# 4) Distribution (Histogram)
plt.figure()
plt.hist(df["total_sales"], bins=10, edgecolor="black")
plt.title("Distribution of Total Sales")
plt.xlabel("Total Sales")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("plots/total_sales_distribution.png")
plt.close()

# 5) Box Plot (Region)
plt.figure()
sns.boxplot(data=df, x="region", y="total_sales")
plt.title("Total Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("plots/sales_by_region_boxplot.png")
plt.close()

# 6) Correlation Heatmap
corr = df[["quantity", "unit_price", "total_sales"]].corr()
plt.figure()
sns.heatmap(corr, annot=True)
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.savefig("plots/correlation_heatmap.png")
plt.close()