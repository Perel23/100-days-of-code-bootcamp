from turtle import Screen, Turtle
from paddle import Paddle
from ball import Ball
import time
from scoreboard import Scoreboard

screen = Screen()
screen.bgcolor("black")
screen.setup(width=800, height=600)
screen.title("Pong")
screen.tracer(0)

r_paddle = Paddle(350, 0)
l_paddle = Paddle(-350, 0)
ball = Ball()
scoreboard = Scoreboard()


screen.listen()
screen.onkey(r_paddle.go_up, "Up")
screen.onkey(r_paddle.go_down, "Down")

screen.onkey(l_paddle.go_up, "w")
screen.onkey(l_paddle.go_down, "s")
sleep_time = 0.1
game_on = True
while game_on:
    time.sleep(sleep_time)
    screen.update()
    ball.move()

    # Detect collision with paddles
    if ball.distance(r_paddle) < 50 and ball.xcor() > 320 or ball.xcor() < -320 and ball.distance(l_paddle) < 50:
            ball.bounce_x()
    # Detect l_paddle miss
    elif ball.xcor() < -380:
            ball.start_over()
            scoreboard.r_point()

    # Detect r_paddle miss
    elif ball.xcor() > 380:
            ball.start_over()
            scoreboard.l_point()



screen.exitonclick()