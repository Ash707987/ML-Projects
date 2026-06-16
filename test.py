import pandas as pd

df = pd.read_csv("notebook/data/StudentsPerformance.csv")

print(df["parental level of education"].unique())