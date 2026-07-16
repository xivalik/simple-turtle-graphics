import turtle

t = turtle.Turtle()
t.speed(10)

t.pencolor("blue")

for i in range(29):
    t.forward(i*20)
    t.left(90)

t.forward(540)
t.left(90)
t.forward(20)
t.left(90)

t.pencolor("red")


t.forward(520)
t.right(90)    

for i in reversed(range(27)):
    t.forward(i*20)
    t.right(90)    

t.left(90)
t.forward(20)

turtle.done()

# <>