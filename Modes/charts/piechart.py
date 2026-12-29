
import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": ["sine", "cosine", "tangent"],
    "Value": [0.5, 0.7, 1.2]
}

df = pd.DataFrame(data)
plt.pie(df["Value"], labels=df["Name"], autopct='%1.1f%%')
plt.title("Pie Chart of Trigonometric Functions")
plt.show()
