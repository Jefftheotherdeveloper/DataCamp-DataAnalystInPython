#DataCamp: "Data Analyst in Python" Course
#Topic: if, elif, else

#Conditional Statements: if, else, elif
#To exit the statements, just continue the Python code without indentation because Python will
#know its not apart of it. The corresponding expression gets run if the condition of the if
#statement it belongs doesn't hold

#if condition :
#   expression
z = 4
if z % 2 == 0 :
    print("checking " + str(z))
    print("z is even")
#elif conditon :
#   expression
elif z % 2 == 1 :
    print("z is divisible by 2")
#else :
#   expression
else:
    print("z is odd")
#--------------------------------------------------------------------------------------------
#Exercise

# Define variables
room = "kit"
area = 14.0
# if statement for room
if room == "kit" :
    print("looking around in the kitchen.")
# if statement for area
if area > 15 :
    print("big place!")

# Define variables
room = "kit"
area = 14.0
# if-else construct for room
if room == "kit" :
    print("looking around in the kitchen.")
else :
    print("looking around elsewhere.")
# if-else construct for area
if area > 15 :
    print("big place!")
else :
    print("pretty small.")

# Define variables
room = "bed"
area = 14.0

# if-elif-else construct for room
if room == "kit":
    print("looking around in the kitchen.")
elif room == "bed":
    print("looking around in the bedroom.")
else:
    print("looking around elsewhere.")

# if-elif-else construct for area
if area > 15:
    print("big place!")
elif area > 10:
    print("medium size, nice!")
else:
    print("pretty small.")
#--------------------------------------------------------------------------------------------