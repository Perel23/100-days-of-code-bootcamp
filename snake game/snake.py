from turtle import Screen, Turtle
MOVE_DISTANCE = 20
UP = 90
DOWN = 270
LEFT = 180
RIGHT = 0
STARTING_POSITIONS = [(0,0), (-20,0), (-40,0)]


class Snake:
    def __init__(self):
        self.body = []           # instance attribute, not a class attribute
        self.create_body()
        self.head = self.body[0]

    def create_body(self):
        for position in STARTING_POSITIONS:
                self.add_segment(position)
        
    def reset(self):
        for seg in self.body:
            seg.goto(1000,1000)
        self.body.clear()
        self.create_body()
        self.head = self.body[0]

    def add_segment(self, pos):
        seg = Turtle(shape="square")
        seg.color("white")
        seg.penup()
        seg.goto(pos)
        self.body.append(seg)

    def extend(self):
        self.add_segment(self.body[-1].position())

    def move(self):
        # move tail segments to the position of the segment ahead of them
        for i in range(len(self.body) - 1, 0, -1):
            new_x = self.body[i - 1].xcor()
            new_y = self.body[i - 1].ycor()
            self.body[i].goto(new_x, new_y)
        # move the head forward
        self.head.forward(MOVE_DISTANCE)

    def up(self):
        if self.head.heading() != DOWN:
            self.head.setheading(UP)

    def down(self):
        if self.head.heading() != UP:
            self.head.setheading(DOWN)

    def left(self):
        if self.head.heading() != RIGHT:
            self.head.setheading(LEFT)

    def right(self):
        if self.head.heading() != LEFT:
            self.head.setheading(RIGHT)