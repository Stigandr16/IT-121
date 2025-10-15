import turtle
t = turtle.Pen()
t.speed(5)
t.width(5)
t.up()

#Drawing the Letter P
t.teleport(-350,200)
t.setheading(270)
t.color('red')
t.down()
t.begin_fill()
t.fd(400)
t.setheading(0)
t.fd(50)
t.setheading(90)
t.fd(200)
t.setheading (0)
t.circle(100,180)
t.fd(50)
t.end_fill()
t.color('white')
t.begin_fill()
t.teleport(-300,150)
t.setheading(270)
t.fd(100)
t.setheading(0)
t.circle(50,180)
t.end_fill()
t.up


#Drawing the Letter T
t.down
t.begin_fill()
t.teleport(-150,200)
t.color('green')
t.setheading(270)
t.fd(50)
t.setheading(0)
t.fd(100)
t.setheading(270)
t.goto(-50,-200)
t.setheading(0)
t.fd(50)
t.goto(0,150)
t.setheading(0)
t.fd(100)
t.setheading(90)
t.fd(50)
t.goto(-150,200)
t.end_fill()
t.up
#Drawing the Letter M

t.teleport(150, 200)
t.down
t.begin_fill()
t.color('blue')
t.goto(150,-200)
t.goto(200,-200)
t.goto(200,125)
t.goto(250,-200)
t.goto(300,-200)
t.goto(350,125)
t.goto(350,-200)
t.goto(400,-200)
t.goto(400,200)
t.goto(325,200)
t.goto(275,-100)
t.goto(225,200)
t.goto(150,200)
t.end_fill()
t.up





