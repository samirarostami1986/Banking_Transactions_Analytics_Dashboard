# Banking Transactions Dashboard (Fictional Data)

This project is a simple data analytics dashboard for banking transactions.
The data is fictional and generated using Python. The goal is to demonstrate
basic skills in data generation, analysis, and dashboard creation.

---

## Dataset

The dataset contains the following columns:

- transaction_id: Unique ID for each transaction
- date: Transaction date
- type: Transaction type (Überweisung, Karte, Lastschrift)
- amount: Transaction amount
- status: Transaction status (success / failed)
- channel: Transaction channel (Online, Mobile, ATM, Branch)

---

## How to generate the dataset

Run the Python script:

python transactions.py

This will create a CSV file:

transactions.csv

---

## Dashboard

You can use this CSV file to create a dashboard in:

- Power BI
- Looker Studio

Recommended visualizations:

1. Trend Diagram (Transaktionsverlauf)
   - Line chart with date on X-axis and amount on Y-axis
   - Optional legend: status

2. Transaction Type Breakdown (Transaktionstypen)
   - Bar chart with type on X-axis and sum(amount) on Y-axis

3. Channel Breakdown (Kanäle)
   - Pie chart or bar chart with channel

4. Success vs Failed
   - Pie chart or stacked bar chart with status

---

## Notes

- This dataset is fictional and used only for learning and portfolio purposes.
- No real customer data is used.

---

## Tools

- Python (pandas)
- Power BI or Looker Studio
