import matplotlib.pyplot as plt
import numpy as np
player = np.array(["Virat","Williamson","ABD","Rohit","Rahul"])
runs = np.array([973,458,567,531,468])
plt.bar(player,runs,color="skyblue")
plt.xlabel("Player")
plt.ylabel("Runs")
plt.title("Highest Runs of an individual")
plt.show()
