from turtle import Turtle



class Car(Turtle):

    def __init__(self, color, starting_position):
        super().__init__()
        self.penup()
        self.color(color)
        self.shape("square")
        self.shapesize(stretch_wid=1, stretch_len=2)
        self.goto(starting_position)

    def move_left(self, move_distance):
        new_x = self.xcor() - move_distance
        self.goto(new_x, self.ycor())
