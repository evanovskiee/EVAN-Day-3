import turtle

layar = turtle.Screen()

t = turtle.Turtle()
t.speed(3)
t.hideturtle() 

panjang = 300
tinggi = 100

t.penup()
t.goto(-150, 50)
t.pendown()

t.color("red", "red")  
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

t.color("white", "white")  
t.begin_fill()
for i in range(2):
    t.forward(panjang)
    t.right(90)
    t.forward(tinggi)
    t.right(90)
t.end_fill()

turtle.done()