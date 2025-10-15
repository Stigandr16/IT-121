import turtle
t = turtle.Pen()
t.speed(5)
def  fib(n):
    if n == 1 or n == 0:
        return 0
    if n == 2:
        return 1
    return fib(n-1) + fib(n-2)



scale = 1
thickness = 1
r = 1
g = 0.1
b = 0.1

t.color((r ,g ,b ))
for i in range (20):
    t.width(thickness * i)
    t.color(r - i/50, g - i/50, b + i/50)
    t.circle(fib(i) * scale, extent=90)
    #thickness = thickness + 0.1
        
