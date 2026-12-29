#DataCamp: "Data Analyst in Python" Course
#Topic: Loop Data Structures Part 2

import pandas as pd
dict = {
    'country': ['Brazil', 'Russia', 'India', 'China', 'South Africa'],
    'capital': ['Brasilia', 'Moscow', 'New Delhi', 'Beijing', 'Pretoria'],
    'area': [8.516, 17.10, 3.286, 9.597, 1.221],
    'population': [200.4, 143.5, 1252, 1357, 52.98]}
brics = pd.DataFrame(dict)
#In pandas, you have to mention explicitly that you want to iterate over the rows by calling
#the "iterrows" method on your dataframe which is specifying another sequence. This method looks
#at the dataframe and on each iteration generates two pieces of data: the label of the row
#and the actual data
for lab, row in brics.iterrows():
    print(lab)
    print(row)

#To print out specific elements, then you will need to subset
#for lab, row in brics.iterrows():
    #print(lab + ": " + row["capital"])

#Adding a new column
#You need to calculate the length of each variables name by selecting then variable column from
#row and then passing it to the "len()" function that determines the number of character in a
#string. Finally, you will need to add this new information to a new column, "name_length" at
#the appropriate location
for lab, row in brics.iterrows():
    brics.loc[lab, "name_length"] = len(row["country"])
    print(brics)

#But this isn't efficient because your creating a series object on every iteration, so you want
#to use the "apply()" function because you won't need a for loop. This works because you are
#selecting the country column from the dataframe and then on that column, you apply the len
#function
brics["name_length"] = brics["country"].apply(len)
print(brics)

#--------------------------------------------------------------------------------------------
#Exercise

#Task 1:
#Write a for loop that iterates over the rows of cars and on each iteration perform two print()
#calls: one to print out the row label and one to print out all of the rows contents.
# Import cars data
#import pandas as pd
#cars = pd.read_csv('cars.csv', index_col = 0)

# Iterate over rows of cars
#for car, row in cars.iterrows():
    #print(car)
    #print(row)

#Task 2:
#Using the iterators lab and row, adapt the code in the for loop such that the first iteration
#prints out "US: 809", the second iteration "AUS: 731", and so on. The output should be in the
#form "country: cars_per_cap". Make sure to print out this exact string (with the correct spacing).
#You can use str() to convert your integer data to a string so that you can print it in conjunction
#with the country label.
# Import cars data
#import pandas as pd
#cars = pd.read_csv('cars.csv', index_col = 0)

# Adapt for loop
#for lab, row in cars.iterrows() :
    #print(lab + ": " + str(row['cars_per_cap']))

#Task 3:
#Replace the for loop with a one-liner that uses .apply(str.upper). The call should give the
#same result: a column COUNTRY should be added to cars, containing an uppercase version of the
#country names. As usual, print out cars to see the fruits of your hard labor
# Import cars data
#import pandas as pd
#cars = pd.read_csv('cars.csv', index_col = 0)

# Use .apply(str.upper)
#for lab, row in cars.iterrows() :
    #cars["COUNTRY"] = cars["country"].apply(str.upper)
#--------------------------------------------------------------------------------------------