import turtle
from turtle import Turtle, Screen
import random

turtle.colormode(255)
angles = [0, 90, 180, 270]

def random_color():
    r = random.randint(0,255)
    g = random.randint(0,255)
    b = random.randint(0,255)
    return r, g, b

tim = Turtle()
tim.shape("turtle")
tim.width(1)
tim.speed(0)

def draw_circles(angle):
    for _ in range(int(360 / angle)):
        tim.circle(100)
        color = random_color()
        tim.color(color)
        tim.setheading(tim.heading() + angle)


draw_circles(5)




screen = Screen()
screen.exitonclick()