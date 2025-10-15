# A sample function that receives values
# (or positional arguments) from the main
# program and prints them.
#
# Functions do not execute unless you call them.
def displayParameters(para1, para2, para3):
    print("Now starting the displayParameters function.")
    print("para1 is", para1)
    print("para2 is", para2)
    print("para3 is", para3)
    print("Now ending the displayParameters function.")

# This example calls the function and
# passes strings to the function.
# Python processing jumps into the function,
# executes the code in the funciton,
# and jumps back to execute the next line in the
# main program.
# Look carefully at the output and print statements
# to track the program flow.
print("Main program debug line 1")
displayParameters("Scooby","Velma","Shaggy")
print("Main program debug line 2")

#This example assigns user input to variables
#and passes the contents of the variables
#to the function.
arg1=input("What is argument 1?")
arg2=input("What is argument 2?")
arg3=input("What is argument 3?")
displayParameters(arg1,arg3,arg2)
print("Main program debug line 3")
