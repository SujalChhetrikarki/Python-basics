import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": ["sine", "cosine", "tangent"],
    "Value": [0.5, 0.7, 1.2]
}

df = pd.DataFrame(data)

plt.plot(df["Name"], df["Value"])
plt.title("Line Graph of Trigonometric Functions")
plt.xlabel("Function")
plt.ylabel("Value")
plt.show()