
import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": ["sine", "cosine", "tangent"],
    "Value": [0.5, 0.7, 1.2]
}

df = pd.DataFrame(data)
plt.bar(df["Name"], df["Value"])
plt.title("Pie Chart of Trigonometric Functions")
plt.show()
