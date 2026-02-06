from turtle import Turtle, Screen
import random

colors = [(33, 21, 81), (183, 58, 20), (242, 117, 43), (97, 45, 55), (253, 209, 114)]

screen = Screen()
screen.colormode(255)

tim = Turtle()
tim.hideturtle()
tim.speed(0)
tim.penup()

MARGIN = 40

def random_color():
    return random.choice(colors)

def print_row(y):
    tim.goto(-screen.window_width()//2 + MARGIN, y)
    for _ in range(10):
        tim.dot(20, random_color())
        tim.forward(50)

def print_rectangle(rows=10):
    y = -screen.window_height()//2 + MARGIN
    for _ in range(rows):
        print_row(y)
        y += 50

print_rectangle()
screen.exitonclick()
