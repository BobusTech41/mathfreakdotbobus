import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-5, 5, 10000)   # 400 points from -5 to 5
y = x**2                       # vectorised: squares every element

plt.plot(x, y)
plt.title("y = x²")
plt.show()