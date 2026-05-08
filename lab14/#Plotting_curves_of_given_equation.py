"""
    source #Plotting_curves_of_given_equation.py

    Task: visualize a mathematical function.
    You need to:
        define a range of x values
        compute sin(x)
        plot the resulting function
    Meaning: studying the behavior of mathematical waves and functions.

    author Protasenya Yulian
    email nasamalashfreak@gmail.com
    version 2025.2.2(EAP) 18.09.2025
    group 10701325
"""


import matplotlib.pyplot as plt
import numpy as np

x = np.arange(0, 2*np.pi, 0.1)

y1 = np.sin(x)
y2 = np.cos(x)

plt.plot(x, y1, label='sin(x)')
plt.plot(x, y2, label='cos(x)')

plt.xlabel('x')
plt.ylabel('y')
plt.title('sin(x) and cos(x) functions')

plt.legend()
plt.grid(True)

plt.show()