from turtle import Turtle, Screen
import random


racing = False
screen = Screen()
screen.setup(width=500, height=400)
bet = screen.textinput(title="Make ur bet", prompt="Enter the color u think will win")
colors = ["red", "orange", "yellow", "green", "blue", "purple"]
turtles = []

y = -70
for i in range(6):
    new_turtle = Turtle(shape="turtle")
    new_turtle.color(colors[i])
    new_turtle.penup()
    new_turtle.goto(x=-230, y=y)
    turtles.append(new_turtle)
    y += 30

if bet:
    racing = True

while racing:
    for turtle in turtles:
        if turtle.xcor() > 230:
            racing = False
            winner_color = turtle.pencolor()
            if winner_color == bet:
                print("U won")
            else:
                print(f"U lose, {winner_color} won")
        speed = random.randint(0,10)
        turtle.forward(speed)

screen.exitonclick()