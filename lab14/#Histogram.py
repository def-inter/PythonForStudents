"""
    source #Histogram.py

    Task: show the distribution of data.
    You need to:
        take a dataset (e.g., ages)
        divide it into intervals (bins)
        count how many values fall into each interval
    Meaning: analyzing how frequently values occur.

    author Protasenya Yulian
    email nasamalashfreak@gmail.com
    version 2025.2.2(EAP) 18.09.2025
    group 10701325
"""


import matplotlib.pyplot as plt

ages = [2,5,70,40,30,45,50,45,43,40,44,
        60,7,13,57,18,90,77,32,21,20,40]

range_values = (0, 100)
bins = 20

plt.hist(ages, bins=bins, range=range_values,
         color='blue', histtype='bar', rwidth=0.8)

plt.xlabel('Age')
plt.ylabel('Number of people')
plt.title('Age distribution histogram')

plt.grid(True, linestyle='--', alpha=0.5)

plt.show()