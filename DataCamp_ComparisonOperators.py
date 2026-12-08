#DataCamp: "Data Analyst in Python" Course
#Topic: ComparisonOperators

import numpy as np
np_height = np.array([1.73, 1.68, 1.71, 1.89, 1.79])
np_weight = np.array([65.4, 59.2, 63.6, 88.4, 68.7])
bmi = np_height / np_weight ** 2
print(bmi)

#We can use comparison operators to compare values and get a specific results. The output will
#print out "True" or "False"
print(bmi > 23)

print(2 < 3)
print(2 == 3)
print(2 <= 3)

#You can use the comparison operators on variables as long as they represent integers.
x = 2
y = 3
print(x < y)

#We work for strings too
print("carl" < "chris")

#Python doesn't allow integers and strings to be compared and if it is done, then you will get
#an error output but floats and integers are exceptions
print(3 < 4.1)

#Comparators Table
#   Comparator     |       Meaning
#       <               Strictly less than
#       <=              Less than or equal
#       >               Strictly greater than
#       >=              Greater than or equal
#       ==              Equal
#       !=              Not equal to
#--------------------------------------------------------------------------------------------
#Exercise

#Write code to see if "True" equals "False", check if -5 * 15 is not equal to 75, compare if
#"pyscript" and "PyScript" are equal, and what is the result if you compare "True" to 1
print(True == False)
print(-5*15 != 75)
print("pyscript" == "PyScript")
print(True == 1)

my_house = np.array([18, 20, 10.75, 9.50])
your_house = np.array([14, 24.8, 14.25, 9])
print(my_house >= 18)
print(my_house < your_house)
#--------------------------------------------------------------------------------------------