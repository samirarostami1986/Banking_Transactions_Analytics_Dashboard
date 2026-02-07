import pandas as pd
import random
from datetime import datetime, timedelta

# ----------------------------
# Config
# ----------------------------
# Number of fictional transactions to generate
n = 500

# Start date for the transactions
start_date = datetime(2024, 1, 1)

# Transaction types
types = ["Überweisung", "Karte", "Lastschrift"]

# Transaction status
status = ["success", "failed"]

# Channel of transaction (Online, Mobile, ATM, Branch)
channels = ["Online", "Mobile", "ATM", "Branch"]

# ----------------------------
# Data Generation
# ----------------------------
data = []

for i in range(1, n + 1):
    # Generate a random date within 120 days from the start date
    date = start_date + timedelta(days=random.randint(0, 120))

    # Randomly choose a transaction type
    ttype = random.choice(types)

    # Generate a random amount between 10 and 3000
    amt = round(random.uniform(10, 3000), 2)

    # Choose transaction status with 90% success and 10% failed
    st = random.choices(status, weights=[0.9, 0.1])[0]

    # Randomly choose the transaction channel
    ch = random.choice(channels)

    # Add the record to the data list
    data.append([i, date.strftime("%Y-%m-%d"), ttype, amt, st, ch])

# Convert the list to a DataFrame
df = pd.DataFrame(
    data,
    columns=["transaction_id", "date", "type", "amount", "status", "channel"]
)

# Save the data to a CSV file
df.to_csv("transactions.csv", index=False)


print("CSV created: transactions.csv")
