import pandas as pd

new_data = {
    "Name": ["Gita", "Rita"],
    "Class": [10, 10],
    "Marks": [88, 92]
}

df = pd.DataFrame(new_data)

df.to_csv(
    "student.csv",
    mode="a",
    index=False,
    header=False
)

print("New data appended successfully!")