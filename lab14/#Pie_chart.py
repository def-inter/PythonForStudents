"""
    source #Pie_chart.py

    Task: show parts of a whole.
    You need to:
        define categories (e.g., daily activities)
        assign values that form a whole (e.g., 24 hours)
        display percentage distribution
    Meaning: showing proportional relationships.

    author Protasenya Yulian
    email nasamalashfreak@gmail.com
    version 2025.2.2(EAP) 18.09.2025
    group 10701325
"""


import matplotlib.pyplot as plt

activities = ['Sleep', 'Study', 'Work', 'Free time']
hours = [8, 6, 6, 4]

colors = ['skyblue', 'orange', 'gray', 'green']

plt.pie(
    hours,
    labels=activities,
    colors=colors,
    shadow=True,
    explode=(0.1, 0, 0, 0),
    autopct='%1.1f%%'
)

plt.title('Student daily routine')
plt.legend()
plt.show()