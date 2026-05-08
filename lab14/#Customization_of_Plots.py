"""
    source #Customization_of_Plots.py

    Task: show how values change in order.
    You need to:
        define x and y sequences
        plot how y changes as x increases
    Meaning: displaying trends or changes over time or steps.

    author Protasenya Yulian
    email nasamalashfreak@gmail.com
    version 2025.2.2(EAP) 18.09.2025
    group 10701325
"""

import matplotlib.pyplot as plt

x = [1,2,3,4,5,6]
week1 = [2,4,1,5,2,6]
week2 = [1,2,3,3,5,7]

plt.plot(x, week1, color='green', linestyle='dashed',
         marker='o', label='Week 1')

plt.plot(x, week2, color='red', linestyle='solid',
         marker='s', label='Week 2')

plt.ylim(0,8)
plt.xlim(1,6)

plt.xlabel('Day')
plt.ylabel('Energy level')
plt.title('Energy comparison over time')

plt.legend()
plt.grid(True, linestyle='--', alpha=0.5)

plt.show()