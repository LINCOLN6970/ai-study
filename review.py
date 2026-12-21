import csv

with open("work_orders_sample.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    rows = list(reader)
print(len(rows))
print(rows[0])
print(rows)
