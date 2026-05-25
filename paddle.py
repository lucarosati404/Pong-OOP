from turtle import Turtle

class Paddle:

    def __init__(self, xcor):
        self.paddle = Turtle()
        self.paddle.color("white")
        self.paddle.shape("square")
        self.paddle.shapesize(5, 1)
        self.paddle.penup()
        self.starting_position=(xcor, 0)
        self.paddle.goto(self.starting_position)

    def move(self, keypress):
        y_cor = self.paddle.ycor()

        if keypress == "Up" and y_cor < 230:
            self.paddle.sety(y_cor + 20)

        elif keypress == "Down" and y_cor > -230:
            self.paddle.sety(y_cor - 20)

    def reset(self):
        self.paddle.goto(self.starting_position)