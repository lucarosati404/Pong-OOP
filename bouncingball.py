from turtle import Turtle
class BouncingBall(Turtle):

    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("white")
        self.pensize(10)
        self.penup()
        self.setheading(0)
        self.goto(-330, 0)
        self.x_move = 10
        self.y_move = 0

    def move(self):
        new_x = self.xcor() + self.x_move
        new_y = self.ycor() + self.y_move
        self.goto(new_x, new_y)

        #add y bouncing
        if self.ycor() > 280 or self.ycor() < -280:
            self.bounce_y()

        #speed limit of 15
        if abs(self.y_move) > 15:
            if self.y_move > 0:
                self.y_move = 15
            else:
                self.y_move = -15

    def bounce_y(self):
        self.y_move *= -1

    def bounce_x(self):
        self.x_move *= -1

    def reset_pos(self, user):
        if user == "USER":
            self.goto(-350 ,0)
            self.x_move = 10
            self.y_move = 0
        elif user == "CPU":
            self.goto(350, 0)
            self.x_move = -10
            self.y_move = 0
