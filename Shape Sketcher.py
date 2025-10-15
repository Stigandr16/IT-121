import turtle
t = turtle.Pen()
t.width(5)
t.speed(5)
t.hideturtle()

#Ask for a shape       
print('''This program draws shapes. Your options are:
Triangle
Square
Rectangle
Trapezoid
Diamond
Pentagon
Hexagon
Circle
Semi-Circle
Crescent
Oval
Star
Heart
Arrow''')

get_shape = ''
while get_shape.lower() != 'quit': #Check for both 'Quit' and 'quit'
    get_shape = input('Please input a shape, enter "Quit" when you are done: ')
    
    #Clear the previous shape
    t.clear()
    
    #Skip the rest of the loop if the user enters "quit"
    if get_shape.lower() == 'quit':
        break
    
    #Drawing a Green Triangle
    if get_shape.lower() == "triangle":
        t.color('DarkGreen')
        t.teleport(-200,-200)
        t.begin_fill()
        t.setheading(0)
        t.fd(400)
        t.setheading(120)
        t.fd(400)
        t.setheading(240)
        t.fd(400)
        t.end_fill()
    
    #Drawing an Orange Square
    elif get_shape.lower() == "square":
        t.color('DarkOrange1')
        t.teleport(-200,-200)
        t.begin_fill()
        t.setheading(0)
        t.fd(400)
        t.setheading(90)
        t.fd(400)
        t.setheading(180)
        t.fd(400)
        t.setheading(270)
        t.fd(400)
        t.end_fill()

    #Drawing a Cyan Rectangle
    elif get_shape.lower() == "rectangle":
        t.color('cyan')
        t.teleport(-200,200)
        t.begin_fill()
        t.setheading(0)
        t.fd(400)
        t.setheading(90)
        t.fd(200)
        t.setheading(180)
        t.fd(400)
        t.setheading(270)
        t.fd(200)
        t.end_fill()
    
    #Drawing a Red Trapezoid
    elif get_shape.lower() == "trapezoid":
        t.color('red')
        t.teleport(-200,-200)
        t.begin_fill()
        t.setheading(0)
        t.fd(400)
        t.setheading(60)
        t.fd(100)
        t.setheading(180)
        t.fd(300)
        t.setheading(240)
        t.fd(100)
        t.end_fill()
    
    #Drawing a Blue Diamond
    elif get_shape.lower() == "diamond":
        t.color('blue')
        t.teleport(0,-200)
        t.begin_fill()
        t.setheading(60)
        t.fd(200)
        t.setheading(120)
        t.fd(200)
        t.setheading(240)
        t.fd(200)
        t.setheading(300)
        t.fd(200)
        t.end_fill()

    #Drawing a Purple Pentagon
    elif get_shape.lower() == "pentagon":
        t.color('purple')
        t.teleport(-200,-200)
        t.begin_fill()
        t.setheading(0)
        for _ in range(5):
            t.fd(200)
            t.setheading(t.heading() + 72)
        t.end_fill()

    #Drawing a Magenta Hexagon
    elif get_shape.lower() == "hexagon":
        t.color('magenta')
        t.teleport(-200,-200)
        t.begin_fill()
        t.setheading(0)
        for _ in range(6):
            t.fd(150)
            t.setheading(t.heading() + 60)
        t.end_fill()

    #Drawing a Green Circle
    elif get_shape.lower() == "circle":
        t.color('DarkGreen')
        t.teleport(0,-200)
        t.begin_fill()
        t.circle(200)
        t.end_fill()
    
    #Drawing a Blue Semi-Circle
    elif get_shape.lower() == "semi-circle":
        t.color('blue')
        t.teleport(-200,0)
        t.begin_fill()
        t.setheading(0)
        t.circle(200,180)
        t.setheading(270)
        t.fd(400)
        t.end_fill()   
    
    #Drawing a Yellow Crescent
    elif get_shape.lower() == "crescent":
        t.color('yellow')
        t.teleport(0,-200)
        t.begin_fill()
        t.circle(200)
        t.end_fill()
        t.color('white')
        t.teleport(100,-200)
        t.begin_fill()
        t.circle(200)
        t.end_fill()
    
    #Drawing a Red Oval
    elif get_shape.lower() == "oval":
        t.color('red')
        t.teleport(0,-150)
        t.begin_fill()
        t.setheading(45)
        for _ in range(2):
            t.circle(100,90)
            t.circle(200,90)
        t.end_fill()

    #Drawing a Gold Star
    elif get_shape.lower() == "star":
        t.color('gold')
        t.teleport(0,100)
        t.begin_fill()
        for _ in range(5):
            t.fd(200)
            t.right(144)
        t.end_fill()

    #Drawing a Pink Heart
    elif get_shape.lower() == "heart":
        t.color('pink')
        t.teleport(0,-100)
        t.begin_fill()
        t.setheading(0)
        t.left(140)
        t.fd(180)
        t.circle(-90,200)
        t.setheading(60)
        t.circle(-90,200)
        t.teleport(0,-100)
        t.end_fill()

    #Drawing a Gray Arrow
    elif get_shape.lower() == "arrow":
        t.color('grey')
        t.teleport(-200,0)
        t.begin_fill()
        t.setheading(0)
        t.fd(300)
        t.setheading(270)
        t.fd(50)
        t.setheading(45)
        t.fd(100)
        t.setheading(135)
        t.fd(100)
        t.setheading(270)
        t.fd(50)
        t.setheading(180)
        t.fd(300)
        t.setheading(270)
        t.teleport(-200,0)
        t.end_fill()
    
    else:
        print("That is not one of the options available")

