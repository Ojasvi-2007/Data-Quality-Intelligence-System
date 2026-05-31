import pandas as pd

from src.loader import load_csv
from src.report_generator import report

#Loading the dataset
df = load_csv("data/employees_large.csv")

rep = report(df, "employees_large.csv")
with open("reports/report.txt", "w", encoding="utf-8") as file:
    file.write(rep)
print(rep)

