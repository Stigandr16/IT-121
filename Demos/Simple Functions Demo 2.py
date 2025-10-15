import turtle
t=turtle.Pen()

#Define functions
def getInfo():
     length=int(input("Length to draw? (0 to stop): "))
     if length != 0:
          direction=int(input("Direction?: "))
     else:
          direction=0
     return(length,direction)

def drawLine(length,direction):
     t.setheading(direction)
     t.forward(length)

#Get information
length,direction=getInfo()

#Main program loop
while length != 0:

     #Draw a line
     drawLine(length,direction)

     #Get information
     length,direction=getInfo()
