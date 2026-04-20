#Karlo Ramsés Del Razo Tovar
from turtle import *
from colorsys import *

bgcolor("black")
speed(0)
pensize(3)

h = 0

def color_random():
    global h
    color(hsv_to_rgb(h, 1, 1))
    h += 0.02

def linea(x1, y1, x2, y2):
    penup()
    goto(x1, y1)
    pendown()
    goto(x2, y2)

# R
color_random()
linea(-280, 100, -280, -100)
linea(-280, 100, -230, 100)
linea(-280, 0, -230, 0)
linea(-230, 100, -230, 0)
linea(-280, 0, -230, -100)

# A
color_random()
linea(-200, -100, -175, 100)
linea(-150, -100, -175, 100)
linea(-190, 0, -160, 0)

# M
color_random()
linea(-120, -100, -120, 100)
linea(-120, 100, -95, 0)
linea(-95, 0, -70, 100)
linea(-70, 100, -70, -100)

# S
color_random()
linea(-40, 100, 10, 100)
linea(-40, 100, -40, 0)
linea(-40, 0, 10, 0)
linea(10, 0, 10, -100)
linea(-40, -100, 10, -100)

# É
color_random()
linea(40, 100, 90, 100)
linea(40, 100, 40, -100)
linea(40, 0, 85, 0)
linea(40, -100, 90, -100)
penup()
goto(65, 115)
pendown()
color_random()
linea(55, 120, 75, 120)

# S
color_random()
linea(120, 100, 170, 100)
linea(120, 100, 120, 0)
linea(120, 0, 170, 0)
linea(170, 0, 170, -100)
linea(120, -100, 170, -100)

hideturtle()
done()