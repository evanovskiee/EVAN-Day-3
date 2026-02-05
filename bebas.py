import turtle

t = turtle.Turtle()
t.speed(0)
t.width(2)
t.hideturtle()

screen = turtle.Screen()
screen.bgcolor("skyblue")

t.penup()
t.goto(0, -50)
t.pendown()
t.color("orange", "yellow")
t.begin_fill()
t.circle(100)
t.end_fill()

t.penup()
t.goto(0, 50)
t.setheading(0)

for i in range(12):
    t.forward(100)
    t.pendown()
    t.forward(40)
    t.penup()
    t.backward(140)
    t.right(30)

turtle.done()
