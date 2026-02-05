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
t.circle(60)
t.end_fill()

t.penup()
t.goto(0, 10)
for i in range(12):
    t.forward(60)
    t.pendown()
    t.forward(30)
    t.penup()
    t.backward(90)
    t.right(30)

def gambar_awan(x, y):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.color("white", "white")
    t.begin_fill()
    t.circle(30)
    t.forward(20)
    t.circle(40)
    t.forward(30)
    t.circle(30)
    t.end_fill()

gambar_awan(-200, 100)
gambar_awan(-50, 150)
gambar_awan(150, 50)

turtle.done()