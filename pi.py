import numpy as np
import matplotlib.pyplot as plt

n = 10000
inside_circle_count = 0
approx = []
for i in range(1, n):
    x = np.random.uniform(-1, 1)
    y = np.random.uniform(-1, 1)
    if x**2 + y**2 <= 1:
        inside_circle_count += 1
    approx.append(4 * (inside_circle_count / i))

plt.plot(list(range(1, n)), approx)
plt.axhline(y=3.1415, color="red")
plt.show()