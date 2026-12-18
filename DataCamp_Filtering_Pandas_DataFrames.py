#DataCamp: "Data Analyst in Python" Course
#Topic: Filtering Pandas DataFrames

import pandas as pd
dict = {
    'country': ['Brazil', 'Russia', 'India', 'China', 'South Africa'],
    'capital': ['Brasilia', 'Moscow', 'New Delhi', 'Beijing', 'Pretoria'],
    'area': [8.516, 17.10, 3.286, 9.597, 1.221],
    'population': [200.4, 143.5, 1252, 1357, 52.98]}
brics = pd.DataFrame(dict)
print(brics['area'])

#You can also use "_.loc" and "_.iloc" will work as the same
print(brics.loc[:, "area"])
print(brics.iloc[:, 2])

#To use operations, it works the same, and you can store it as another variable too
print(brics["area"] > 8)
is_huge = brics["area"] > 8

#To subset the Pandas DataFrame, you need to place your new variable name inside your
#array's name in square brackets
print(brics[is_huge])

#To make this even simpler, you can write the code that defines your variable inside
#of the square brackets of your array
brics[brics["area"] > 8]

#Since Pandas is built on NumPy then you can use the same function on NumPy too, lets say you
#want to keep "observations" between specific values than you can use the "logical_and()"
#function and then place it in square brackets to subset it appropriately
import numpy as np
np.logical_and(brics["area"] > 8, brics["area"] < 10)
brics[np.logical_and(brics["area"] > 8, brics["area"] < 10)]
#--------------------------------------------------------------------------------------------
#Exercise



#--------------------------------------------------------------------------------------------