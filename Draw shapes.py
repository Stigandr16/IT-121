import turtle
t = turtle.Pen()
t.width(5)
t.speed(5)
t.hideturtle()

t.color('brown')
t.teleport(-25,200)
t.begin_fill()
t.teleport(25,-200)
t.teleport(25,100)
t.teleport(200,100)
t.end_fill()
