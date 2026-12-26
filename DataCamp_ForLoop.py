#DataCamp: "Data Analyst in Python" Course
#Topic: For Loop

#For each variable in a sequence, execute the expressions.
#   Syntax:
#   for variable in sequence :
#       expression

fam = [1.73, 1.68, 1.71, 1.89]
print(fam)

#You could print out each element in the entire list separately by calling the subsetting
#operations "print(fam[0]... print(fam[1])...)" but that is very repetitive and when dealing
#with large lists and arrays, the numbers can become too large to do manually. Instead, you
#can use a for loop
for height in fam :
    print(height)
#The word "Height" (variable's name) is an arbitrary name which means you can change it for
#anything else

#Using for loops means we don't have access to the index of the elements you're iterating over
#so we would have to use "enumerate()". It is a built-in function that adds an automatic counter
#to an iterable (like lists, tuple, string) and returns pairs of (index, value)
#Enumerate example:
#   languages = ["Python", "Java", "C++"]
#   for index, language in enumerate(languages) :
#       print(index, language)

for index, height in enumerate(fam) :
    print("index :" + str(index) + " height: " + str(height))

#For loops can also work for strings too
for c in "family" :
    print(c.capitalize())
#--------------------------------------------------------------------------------------------
#Exercise

#Task 1:
#Update the print() statement so that on each run, a line of the form "room x: y" should be
#printed, where x is the index of the list element and y is the actual list element, i.e. the
#area. Make sure to print out this exact string, with the correct spacing.
# areas list
areas = [11.25, 18.0, 20.0, 10.75, 9.50]

# Change for loop to use enumerate() and update print()
for index, house in enumerate(areas) :
    print("room " + str(index) + ": " + str(house))

#Task 2:
#Adapt the print() function in the for loop so that the first printout becomes "room 1: 11.25",
#the second one "room 2: 18.0" and so on.
for index, area in enumerate(areas) :
    print("room " + str(index+1) + ": " + str(area))

#Task 3:
#Write a for loop that goes through each sublist of house and prints out the x is y sqm, where
#x is the name of the room and y is the area of the room.
# house list of lists
house = [["hallway", 11.25],
         ["kitchen", 18.0],
         ["living room", 20.0],
         ["bedroom", 10.75],
         ["bathroom", 9.50]]

# Build a for loop from scratch
for room in house:
    print("the " + room[0] + " is " + str(room[1]) + " sqm")
#--------------------------------------------------------------------------------------------