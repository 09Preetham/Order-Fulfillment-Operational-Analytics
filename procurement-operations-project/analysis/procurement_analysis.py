import pandas as pd

# ==============================
# Load Dataset
# ==============================

file_path = "data/procurement_data.csv"
df = pd.read_csv(file_path)

print("Dataset Loaded Successfully!")
print("Total Records:", len(df))
print("-" * 50)


# ==============================
# Date Conversion
# ==============================

df["Order_Date"] = pd.to_datetime(df["Order_Date"])
df["Expected_Delivery_Date"] = pd.to_datetime(df["Expected_Delivery_Date"])
df["Delivery_Date"] = pd.to_datetime(df["Delivery_Date"])


# ==============================
# SLA Calculation
# ==============================

df["SLA_Compliance"] = df["SLA_Met"].map({"Yes": 1, "No": 0})

overall_sla = df["SLA_Compliance"].mean() * 100

print(f"Overall SLA Compliance: {overall_sla:.2f}%")
print("-" * 50)


# ==============================
# Supplier Performance Analysis
# ==============================

supplier_perf = df.groupby("Supplier_Name").agg(
    Total_Orders=("Order_ID", "count"),
    SLA_Compliance_Percent=("SLA_Compliance", "mean"),
    Avg_Delay_Days=("Delivery_Delay_Days", "mean"),
    Avg_Order_Value=("Order_Value", "mean")
).reset_index()

supplier_perf["SLA_Compliance_Percent"] *= 100

print("Supplier Performance Summary:")
print(supplier_perf.sort_values(by="SLA_Compliance_Percent"))
print("-" * 50)


# ==============================
# Category Analysis
# ==============================

category_analysis = df.groupby("Category").agg(
    Total_Orders=("Order_ID", "count"),
    Avg_Order_Value=("Order_Value", "mean"),
    Avg_Delay=("Delivery_Delay_Days", "mean")
).reset_index()

print("Category Performance:")
print(category_analysis)
print("-" * 50)


# ==============================
# Region Analysis
# ==============================

region_analysis = df.groupby("Region").agg(
    Total_Orders=("Order_ID", "count"),
    SLA_Compliance=("SLA_Compliance", "mean"),
    Avg_Delay=("Delivery_Delay_Days", "mean")
).reset_index()

region_analysis["SLA_Compliance"] *= 100

print("Region Performance:")
print(region_analysis)
print("-" * 50)


# ==============================
# Catalog Error Analysis
# ==============================

catalog_errors = df["Catalog_Error"].value_counts(normalize=True) * 100

print("Catalog Error Percentage:")
print(catalog_errors)
print("-" * 50)


# ==============================
# High Risk Supplier Identification
# ==============================

high_risk_suppliers = supplier_perf[
    (supplier_perf["SLA_Compliance_Percent"] < 80) |
    (supplier_perf["Avg_Delay_Days"] > 3)
]

print("High Risk Suppliers (Low SLA / High Delay):")
print(high_risk_suppliers)
print("-" * 50)


# ==============================
# Order Turnaround Time
# ==============================

df["Turnaround_Days"] = (
    df["Delivery_Date"] - df["Order_Date"]
).dt.days

avg_turnaround = df["Turnaround_Days"].mean()

print(f"Average Order Turnaround Time: {avg_turnaround:.2f} days")
print("-" * 50)


# ==============================
# Monthly Trend Analysis
# ==============================

df["Month"] = df["Order_Date"].dt.to_period("M")

monthly_trend = df.groupby("Month").agg(
    Orders=("Order_ID", "count"),
    Avg_Delay=("Delivery_Delay_Days", "mean"),
    SLA=("SLA_Compliance", "mean")
).reset_index()

monthly_trend["SLA"] *= 100

print("Monthly Procurement Trend:")
print(monthly_trend.tail(10))
print("-" * 50)


# ==============================
# Save Reports
# ==============================

supplier_perf.to_csv("analysis/supplier_performance_report.csv", index=False)
category_analysis.to_csv("analysis/category_report.csv", index=False)
region_analysis.to_csv("analysis/region_report.csv", index=False)
monthly_trend.to_csv("analysis/monthly_trend_report.csv", index=False)

print("Reports Generated Successfully!")
print("Files saved in /analysis folder")
