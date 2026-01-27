# Retail Sales Analysis (HackerRank-Style)

## 📌 Overview
This project solves a **judge-style (HackerRank / LeetCode)** data analysis problem using:

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn

The program:
- Reads input from **STDIN**
- Prints results to **STDOUT** in a strict format
- Saves plots to disk (not printed)

---

## 📥 Input Format
- First line: Integer **N** (number of records)
- Next **N** lines (CSV format):

order_id,order_date,customer_id,region,product_category,quantity,unit_price

### Example
15
1,2023-01-05,C101,East,Electronics,2,1200
2,2023-01-07,C102,West,Clothing,5,40
3,2023-01-10,C101,East,Electronics,1,1200
4,2023-02-02,C103,North,Furniture,1,850
5,2023-02-05,C104,South,Clothing,3,45
6,2023-02-20,C105,West,Electronics,2,1100
7,2023-03-03,C102,West,Furniture,1,900
8,2023-03-15,C106,East,Clothing,4,50
9,2023-03-18,C101,East,Furniture,1,950
10,2023-04-01,C107,South,Electronics,3,1150
11,2023-04-05,C104,South,Furniture,2,880
12,2023-04-12,C108,North,Clothing,6,35
13,2023-05-02,C109,West,Electronics,1,1250
14,2023-05-08,C102,West,Clothing,2,45
15,2023-05-15,C110,East,Electronics,2,1180

---

## 📤 Output Format (STDOUT)
MEAN_TOTAL_SALES=<value>
MEDIAN_TOTAL_SALES=<value>
STD_TOTAL_SALES=<value>
TOP_REGION=<region>
TOP_CATEGORY=<category>
TOP_CUSTOMER=<customer_id>
TOP_MONTH=<YYYY-MM>


- Numeric values are rounded to **2 decimal places**
- Output format must match exactly

---

## 📊 Analysis Performed
- Total sales calculation
- Statistical analysis using NumPy
- Aggregation and grouping using Pandas
- Monthly time-series analysis
- Identification of top region, category, customer, and month

---

## 📈 Visualizations (Saved Only)
Plots are saved under the `/plots` directory:
- Monthly sales trend
- Sales by region
- Sales by product category
- Sales distribution
- Sales by region (box plot)
- Correlation heatmap

> Plots are not printed to STDOUT (judge-style behavior)

---

## 📂 Project Structure
retail-sales-analysis/
├── solution.py
├── README.md
├── requirements.txt
└── plots/


---

## ▶️ How to Run
```bash
pip install -r requirements.txt
python solution.py < input.txt 
