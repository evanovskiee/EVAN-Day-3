import turtle

layar = turtle.Screen()

t = turtle.Turtle()
t.speed(3)

panjang = 300
tinggi = 100

t.penup()
t.goto(-150, 50)
t.pendown()

t.color("black", "red") 
t.begin_fill()
for i in range(2):
    t.forward(panjang)
    t.right(90)
    t.forward(tinggi)
    t.right(90)
t.end_fill()

t.penup()
t.goto(-150, -50)
t.pendown()

t.color("black", "white") 
t.begin_fill()
for i in range(2):
    t.forward(panjang)
    t.right(90)
    t.forward(tinggi)
    t.right(90)
t.end_fill()

t.hideturtle()

turtle.done()