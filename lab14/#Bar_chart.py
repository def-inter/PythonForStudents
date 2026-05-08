"""
    source #Bar_chart.py


    Task: compare values across different categories.
    You need to:
        define a set of categories (e.g., one, two, three)
        assign a numerical value to each category
        visually compare their sizes
    Meaning: comparison of quantities between groups.

    author Protasenya Yulian
    email nasamalashfreak@gmail.com
    version 2025.2.2(EAP) 18.09.2025
    group 10701325
"""

import matplotlib.pyplot as plt

students = ['Anna', 'Boris', 'Carla', 'David', 'Eva']
scores = [80, 30, 40, 60, 50]

colors = ['red', 'green', 'blue', 'orange', 'purple']

plt.bar(students, scores, color=colors, width=0.6)

plt.xlabel('Students')
plt.ylabel('Scores')
plt.title('Exam results')

plt.grid(True, linestyle='--', alpha=0.5)

plt.show()