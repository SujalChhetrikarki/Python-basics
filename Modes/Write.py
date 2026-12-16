import pandas as pd

data = {
    'Name': ['Lumi', 'Nhorchhen', 'Pujan', 'Serap'],
    'Class': [10, 10, 10, 10],  
    'Marks': [40, 90, 78, 88]
}
df = pd.DataFrame(data)

df.to_csv('Modes/student.csv', index=False)

print("DataFrame written to student.csv successfully.")