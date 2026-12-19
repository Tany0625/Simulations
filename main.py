import matplotlib.pyplot as plt
import numpy as np

fig, ax = plt.subplots()             # Create a figure containing a single Axes.
fig2, ax2 , ax3 = plt.subplot()
ax2.plot([1,3,4],[2,5,7])
ax3.plot([5,6,8],[5,8,2])
ax.plot([1, 2, 3, 4], [1, 4, 2, 3])  # Plot some data on the Axes.
plt.show()    