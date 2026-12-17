# A program in the same folder as the scratch file csv.py.
import csv

with open("../data/small/sales_sample.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        print(row["transaction_id"])
