#Karlo Ramsés Del Razo Tovar
from turtle import *
import random

bgcolor("black")
speed(0)

def pluma(x, y, size, color):
    penup()
    goto(x, y)
    pendown()
    pencolor(color)
    fillcolor(color)
    begin_fill()
    circle(size, steps=3)  # triángulo como pluma estilizada
    end_fill()

# Cuerpo
penup()
goto(0, -150)
pendown()
color("saddle brown")
begin_fill()
circle(120)
end_fill()

# Cabeza
penup()
goto(0, 80)
pendown()
color("peru")
begin_fill()
circle(90)
end_fill()

# Ojos
for x in [-40, 40]:
    penup()
    goto(x, 130)
    pendown()
    color("white")
    begin_fill()
    circle(30)
    end_fill()
    penup()
    goto(x, 130)
    pendown()
    color("black")
    begin_fill()
    circle(15)
    end_fill()

# Pico
penup()
goto(0, 100)
pendown()
color("gold")
begin_fill()
goto(-15, 70)
goto(15, 70)
goto(0, 100)
end_fill()

# Plumas decorativas
colors = ["sienna", "chocolate", "dark goldenrod", "peru"]
for i in range(50):
    x = random.randint(-80, 80)
    y = random.randint(-150, 50)
    pluma(x, y, random.randint(5, 10), random.choice(colors))

# Patas con garras
color("goldenrod")
pensize(5)
for x in [-40, 40]:
    penup()
    goto(x, -150)
    pendown()
    goto(x, -180)
    for claw in [-10, 0, 10]:
        penup()
        goto(x+claw, -180)
        pendown()
        goto(x+claw, -190)

# Alas extendidas
color("saddle brown")
pensize(3)

# Ala izquierda
penup()
goto(-120, 50)
pendown()
begin_fill()
setheading(180)
circle(150, 90)  # arco amplio hacia la izquierda
end_fill()

# Ala derecha
penup()
goto(120, 50)
pendown()
begin_fill()
setheading(0)
circle(-150, 90)  # arco amplio hacia la derecha
end_fill()

hideturtle()
done()