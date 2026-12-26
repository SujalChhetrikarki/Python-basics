import pandas as pd
import matplotlib.pyplot as plt

date = ['2023-01-01', '2023-01-02', '2023-01-03', '2023-01-04']
marks = [40, 90, 78, 88]

plt.plot(date, marks)
plt.xlabel('Date')
plt.ylabel('Marks')
plt.title('Student Marks Over Time')
plt.show()

