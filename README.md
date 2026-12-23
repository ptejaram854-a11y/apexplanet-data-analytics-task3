
# ApexPlanet Data Analytics Internship — Task 3
## Deep-Dive Analysis & Interactive Dashboarding

### Core KPIs Defined
1. **Total Revenue** (`SUM(Total_Spent)`) — Overall sales performance (`139,399,439.65`).
2. **Total Orders** (`SUM(Order_Count)`) — Total transaction volume (`1,000`).
3. **Unique Customers** (`COUNT(Customer_Name)`) — Active customer base (`425`).
4. **Average Order Value (AOV)** (`Total Revenue / Total Orders`) — Average revenue per transaction.
5. **Revenue per Customer** (`Total Revenue / Unique Customers`) — Average customer value.

### Deep-Dive Analysis: Customer Segmentation
Using quantile business rules in `task3_deep_dive.py`, customers were segmented into **High Value**, **Medium Value**, and **Low Value** based on total spend.
- **Script:** `task3_deep_dive.py`
- **Segmented Data:** `customer_segments.csv`
- **Chart:** `task3_customer_segments.png`

### Interactive Dashboard (Data Studio)
- **Live Dashboard:** https://datastudio.google.com/reporting/54f969db-dcf0-428b-a7eb-1a150653fc13
