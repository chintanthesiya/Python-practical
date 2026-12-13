# Pandas: used to store, read and analyse tabular data

import pandas as pd

data = {
    "Name": ["Amit", "Neha", "Raj", "Mina"],
    "Marks": [78, 92, 65, 85]
}

df = pd.DataFrame(data)

print("Student Data:")
print(df)

print("\nStudents who scored 80 or more:")
print(df[df["Marks"] >= 80])

print("\nAverage marks:", df["Marks"].mean())
