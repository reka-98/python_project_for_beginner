import matplotlib.pyplot as plt
import numpy as np


categories = ["python","java","c++"]

frequently = np.array([6,7,4])

my_dict = {
    "color":"green",
    "marker":"o",
    "markerfacecolor":"red"
}
plt.figure(figsize=(8,5))
plt.plot(categories, frequently, **my_dict)
plt.title("Statistic", fontsize = 24)
plt.xlabel("Language", fontsize = 15)
plt.ylabel("Frequency",fontsize = 15)
plt.tick_params(axis = "x", labelsize = 15)
plt.show()
