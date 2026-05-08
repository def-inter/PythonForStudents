"""
    source #Plotting_two_or_more_lines_on_same_plot.py

    Task: compare two datasets on the same graph.
    You need to:
        use the same x-axis for both datasets
        plot two different y-series
        compare their behavior visually
    Meaning: comparing two processes or objects.

    author Protasenya Yulian
    email nasamalashfreak@gmail.com
    version 2025.2.2(EAP) 18.09.2025
    group 10701325
"""

import matplotlib.pyplot as plt

x = [1,2,3]

student_a = [2,4,1]
student_b = [4,1,3]

plt.plot(x, student_a, label='Student A', marker='o')
plt.plot(x, student_b, label='Student B', marker='s')

plt.xlabel('Test number')
plt.ylabel('Score')
plt.title('Student performance comparison')

plt.legend()
plt.grid(True)

plt.show()