# Seaborn: used to create attractive statistical graphs

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = {
    "Study_Hours": [1, 2, 3, 4, 5, 6],
    "Marks": [35, 42, 55, 63, 78, 88]
}

df = pd.DataFrame(data)

sns.scatterplot(data=df, x="Study_Hours", y="Marks")
plt.title("Study Hours and Marks")
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.show()
