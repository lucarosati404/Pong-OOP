from turtle import Turtle
class Scoreboard(Turtle):
    def __init__(self, user):
        super().__init__()
        self.user = user
        self.score = 0
        self.color("white")
        self.penup()
        if user == "USER":
            self.goto(-200, 250)
        elif user == "CPU":
            self.goto(200, 250)
        self.hideturtle()
        self.update_scoreboard()

    def update_scoreboard(self):
        """Delete the old score and write the new one."""
        self.clear()
        self.write(f"{self.score}", align="center", font=('Arial', 20, 'bold'))

    def increase_score(self):
        """increase the score and update the scoreboard."""
        self.score += 1
        self.update_scoreboard()