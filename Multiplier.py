#This is a simple multiplication program
print ("Multiplier Assignment")

#Getting two numbers from user
x = input("Enter a number: ")
y = input("Enter another number: ")

#Convert numbers to intergers
x = int(x)
y = int(y)

#Printing the differnt mathematical results of those numbers
print ("X is", x)
print ("Y is", y)
print (f"The sum of {x} by {y} is {x+y}")
print (f"The difference of {x} by {y} is {x-y}")
print (f"The multiplication of {x} by {y} is {x*y}")
print (f"The division of {x} by {y} is {x/y}")
print (f"The power of {x} by {y} is {x**y}")
print (f"The percentage of {x} by {y} is {float((x*y)/100)}%")

