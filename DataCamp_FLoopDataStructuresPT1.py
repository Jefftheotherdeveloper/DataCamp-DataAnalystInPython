#DataCamp: "Data Analyst in Python" Course
#Topic: Loop Data Structures Part 1

#The way how you define the "sequence" over which you're iterating will differ depending on the
#data structure.

#Dictionary:
#You want to define the sequence in the for loop
#"World" is our dictionary, containing country names as keys and corresponding populations as
#values.
world = { "afghanistan":30.55,
          "albania":2.77,
          "algeria":39.21 }
#Python sees that you expect two values in every iteration like enumerate did before you when
#wanted the index and value from a list element but Python doesn't know to go about this so you
#have to call the method "items()" on your dictionary which generate a key and value in each iteration
for key, value in world.items():
    print(key + " -- " + str(value))
#The order matters because the first variable gets the key and the second one gets the value

#NumPy Array:   You can use a normal for loop
import numpy as np
np_height = np.array([1.73, 1.68, 1.71, 1.89, 1.79])
np_weight = np.array([65.4, 59.2, 63.6, 88.4, 68.7])
bmi = np_weight / np_height ** 2
for val in bmi :
    print(val)

#2D NumPy Arrays:   You need to use a NumPu function called "nditer()"
#The input is the array you want to iterate over
import numpy as np
np_height = np.array([1.73, 1.68, 1.71, 1.89, 1.79])
np_weight = np.array([65.4, 59.2, 63.6, 88.4, 68.7])
meas = np.array([np_height, np_weight])
for val in np.nditer(meas) :
    print(meas)
#--------------------------------------------------------------------------------------------
#Exercise

#Task 1:
#Write a for loop that goes through each key:value pair of europe. On each iteration, "the
# capital of x is y" should be printed out, where x is the key and y is the value of the pair.
# Definition of dictionary
europe = {'spain': 'madrid', 'france': 'paris', 'germany': 'berlin',
          'norway': 'oslo', 'italy': 'rome', 'poland': 'warsaw', 'austria': 'vienna'}

# Iterate over europe
for key, value in europe.items():
    print("the capital of " + key + " is " + str(value))
#--------------------------------------------------------------------------------------------