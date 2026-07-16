import os
import pandas as pd

# Resolve the data directory relative to this file's location,
# so it works no matter what folder you run the app from.
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "..", "data")


def load_data():

    customers = pd.read_csv(os.path.join(DATA_DIR, "customers.csv"))

    accounts = pd.read_csv(os.path.join(DATA_DIR, "accounts.csv"))

    transactions = pd.read_csv(os.path.join(DATA_DIR, "transactions.csv"))

    loans = pd.read_csv(os.path.join(DATA_DIR, "loans.csv"))

    return {

        "customers": customers,

        "accounts": accounts,

        "transactions": transactions,

        "loans": loans

    }