# Matplotlib: used to create graphs and charts

import matplotlib.pyplot as plt

days = ["Mon", "Tue", "Wed", "Thu", "Fri"]
sales = [12, 18, 15, 22, 25]

plt.plot(days, sales, marker="o")
plt.title("Weekly Sales")
plt.xlabel("Days")
plt.ylabel("Sales")
plt.grid(True)
plt.show()
