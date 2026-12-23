import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned dataset from Task 1
df = pd.read_csv("cleaned_sales_data.csv")
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# -----------------------------------
# 1. CORE KPIs
# -----------------------------------
total_revenue = df["Total_Sales"].sum()
total_orders = len(df)
unique_customers = df["Customer_Name"].nunique()
avg_order_value = total_revenue / total_orders
revenue_per_customer = total_revenue / unique_customers

# Repeat customer rate
orders_per_customer = df.groupby("Customer_Name").size()
repeat_customers = (orders_per_customer > 1).sum()
repeat_rate = (repeat_customers / unique_customers) * 100

print("=== CORE KPIs ===")
print(f"Total Revenue:          {total_revenue:,.2f}")
print(f"Total Orders:           {total_orders:,}")
print(f"Unique Customers:       {unique_customers:,}")
print(f"Average Order Value:    {avg_order_value:,.2f}")
print(f"Revenue per Customer:   {revenue_per_customer:,.2f}")
print(f"Repeat Customer Rate:   {repeat_rate:.2f}%")

# -----------------------------------
# 2. CUSTOMER SEGMENTATION (DEEP-DIVE)
# -----------------------------------
cust = df.groupby("Customer_Name").agg(
    Total_Spent=("Total_Sales", "sum"),
    Order_Count=("Order_ID", "count"),
    Avg_Order_Value=("Total_Sales", "mean"),
    Last_Order=("Order_Date", "max")
).reset_index()

# Business-rule segmentation using quantiles
q33 = cust["Total_Spent"].quantile(0.33)
q66 = cust["Total_Spent"].quantile(0.66)

def assign_segment(spent):
    if spent >= q66:
        return "High Value"
    elif spent >= q33:
        return "Medium Value"
    else:
        return "Low Value"

cust["Segment"] = cust["Total_Spent"].apply(assign_segment)

print("\n=== CUSTOMER SEGMENTATION SUMMARY ===")
seg_summary = cust.groupby("Segment").agg(
    Customers=("Customer_Name", "count"),
    Total_Revenue=("Total_Spent", "sum"),
    Avg_Revenue=("Total_Spent", "mean"),
    Avg_Orders=("Order_Count", "mean")
).round(2)
print(seg_summary)

# Save segmented dataset for Dashboard / GitHub
cust.to_csv("customer_segments.csv", index=False)

# Save segment chart
sns.set_theme(style="whitegrid")
plt.figure(figsize=(7, 5))
order = ["High Value", "Medium Value", "Low Value"]
sns.barplot(
    data=seg_summary.reset_index(),
    x="Segment",
    y="Total_Revenue",
    order=order,
    palette="viridis"
)
plt.title("Total Revenue by Customer Segment")
plt.xlabel("Customer Segment")
plt.ylabel("Total Revenue")
plt.tight_layout()
plt.savefig("task3_customer_segments.png")
plt.close()

print("\nDone! Saved 'customer_segments.csv' and 'task3_customer_segments.png' in Downloads.")