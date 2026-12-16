#DataCamp: "Data Analyst in Python" Course
#Topic: Boolean Operators

#The "And" operator takes two booleans and returns true only if the booleans themselves are
#true. We can also use the results of comparisons
x = 12
print(x > 5 and x < 15)

#The "Or" operation only needs one of the two booleans for it to be true
y = 5
print(y < 7 or y > 13)

#The "not" operation negates the boolean value you are using. Typically useful when combining
#different boolean operations and want to negate the results

#When working with NumPy, you will get an error if you use "and", "or", "not" normally because
#it is ambiguous
import numpy as np
np_height = np.array([1.73, 1.68, 1.71, 1.89, 1.79])
np_weight = np.array([65.4, 59.2, 63.6, 88.4, 68.7])
bmi = np_height / np_weight ** 2
print(bmi)
print(bmi > 0.000100000)
#Meaning you need to use NumPy's array equivalents of the boolean operations:
#"logical_and()"
#"logical_or()"
#"logical_not()"
print(np.logical_and(bmi > 0.000100000, bmi < 0.000300000))
#If you want to actually see the specific element in the array, you must call for the array's
#name inside of sqaure brackets
print(bmi[np.logical_and(bmi > 0.00010000, bmi < 0.000300000)])
#--------------------------------------------------------------------------------------------
#Exercise

# Define variables
my_kitchen = 18.0
your_kitchen = 14.0
# my_kitchen bigger than 10 and smaller than 18?
print(my_kitchen > 10 and my_kitchen < 18)
# my_kitchen smaller than 14 or bigger than 17?
print(my_kitchen < 14 or my_kitchen > 17)
# Double my_kitchen smaller than triple your_kitchen?
print(my_kitchen * 2 and your_kitchen * 3)

# Create arrays
import numpy as np
my_house = np.array([18.0, 20.0, 10.75, 9.50])
your_house = np.array([14.0, 24.0, 14.25, 9.0])
# my_house greater than 18.5 or smaller than 10
print(np.logical_or(my_house > 18.5, my_house < 10))
# Both my_house and your_house smaller than 11
print(np.logical_and(my_house < 11, your_house < 11))
#--------------------------------------------------------------------------------------------