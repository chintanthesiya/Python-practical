# Turtle: used for drawing shapes and simple graphics

import turtle

pen = turtle.Turtle()
pen.speed(3)

for i in range(4):
    pen.forward(100)
    pen.right(90)

pen.penup()
pen.goto(0, -130)
pen.write("Square", align="center", font=("Arial", 14, "normal"))

turtle.done()
