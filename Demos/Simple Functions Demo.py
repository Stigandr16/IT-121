import turtle
t=turtle.Pen()

#Get information
length=int(input("Length to draw? (0 to stop): "))
if length != 0:
     direction=int(input("Direction?: "))
else:
     direction=0

#Main program loop
while length != 0:

     #Draw a line
     t.setheading(direction)
     t.forward(length)

    #Get information
     length=int(input("Length to draw? (0 to stop): "))
     if length != 0:
          direction=int(input("Direction?: "))
     else:
          direction=0
