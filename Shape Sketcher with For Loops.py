import turtle
t = turtle.Pen()
t.width(5)
t.speed(5)
t.hideturtle()

# Ask for a shape       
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
Oval''')

while True:
    get_shape = input('Please input a shape, enter "Quit" when you are done: ')
    
    # Skip the rest of the loop if the user enters "quit"
    if get_shape.lower() == 'quit':
        break

    num_shape = int(input('How many shapes would you like to draw? '))
    
    for i in range(num_shape):
        # Drawing a Green Triangle
        if get_shape.lower() == "triangle":
            t.color('DarkGreen')
            t.begin_fill()
            t.setheading(0)
            t.fd(100)
            t.left(120)
            t.fd(100)
            t.left(120)
            t.fd(100)
            t.left(120)
            t.end_fill()

        # Drawing an Orange Square
        elif get_shape.lower() == "square":
            t.color('DarkOrange1')
            t.begin_fill()
            for _ in range(4):
                t.fd(100)
                t.left(90)
            t.end_fill()

        # Drawing a Cyan Rectangle
        elif get_shape.lower() == "rectangle":
            t.color('cyan')
            t.begin_fill()
            for _ in range(2):
                t.fd(150)
                t.left(90)
                t.fd(100)
                t.left(90)
            t.end_fill()

        # Drawing a Red Trapezoid
        elif get_shape.lower() == "trapezoid":
            t.color('red')
            t.begin_fill()
            t.fd(100)
            t.left(60)
            t.fd(50)
            t.left(120)
            t.fd(150)
            t.left(120)
            t.fd(50)
            t.left(60)
            t.end_fill()

        # Drawing a Blue Diamond
        elif get_shape.lower() == "diamond":
            t.color('blue')
            t.begin_fill()
            t.setheading(45)
            t.fd(100)
            t.left(90)
            t.fd(100)
            t.left(90)
            t.fd(100)
            t.left(90)
            t.fd(100)
            t.end_fill()

        # Drawing a Purple Pentagon
        elif get_shape.lower() == "pentagon":
            t.color('purple')
            t.begin_fill()
            for _ in range(5):
                t.fd(100)
                t.left(72)
            t.end_fill()

        # Drawing a Magenta Hexagon
        elif get_shape.lower() == "hexagon":
            t.color('magenta')
            t.begin_fill()
            for _ in range(6):
                t.fd(100)
                t.left(60)
            t.end_fill()

        # Drawing a Green Circle
        elif get_shape.lower() == "circle":
            t.color('DarkGreen')
            t.begin_fill()
            t.circle(50)
            t.end_fill()

        # Drawing a Blue Semi-Circle
        elif get_shape.lower() == "semi-circle":
            t.color('blue')
            t.begin_fill()
            t.circle(50, 180)
            t.left(90)
            t.fd(100)
            t.end_fill()

        # Drawing a Red Oval
        elif get_shape.lower() == "oval":
            t.color('red')
            t.begin_fill()
            t.setheading(45)
            for _ in range(2):
                t.circle(50, 90)
                t.circle(100, 90)
            t.end_fill()

        else:
            print("That is not one of the options available")

        # Move to a new position for the next shape
        t.penup()
        t.right(360 / num_shape)
        t.fd(150)
        t.pendown()
