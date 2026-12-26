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
    print("index " + str(index) + " height " + str(height))

#For loops can also work for strings
for c in "family" :
    print(c.capitalize())
#--------------------------------------------------------------------------------------------
#Exercise


#--------------------------------------------------------------------------------------------