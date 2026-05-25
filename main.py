from turtle import Screen, Turtle
from paddle import Paddle
from bouncingball import BouncingBall
from scoreboard import Scoreboard
from tkinter import messagebox
import time

def draw_middle_line():
    pointer = Turtle()
    pointer.hideturtle()
    pointer.color("white")
    pointer.penup()
    pointer.goto(0, 300)
    pointer.setheading(270)
    pointer.pensize(4)
    for _ in range(15):
        pointer.pendown()
        pointer.forward(20)
        pointer.penup()
        pointer.forward(20)

def reset_game():
    user_paddle.reset()
    cpu_paddle.reset()
    time.sleep(0.5)

def start_game():

    is_on = True
    while is_on:
        screen.update()
        time.sleep(0.03)
        ball.move()

        # cpu paddle effect
        if ball.xcor() > 320 and ball.x_move > 0 and ball.distance(cpu_paddle.paddle) < 50:
            ball.bounce_x()
            contact_y = (ball.ycor() - cpu_paddle.paddle.ycor()) * 0.15
            ball.y_move += contact_y

        # user paddle effect
        elif ball.xcor() < -320 and ball.x_move < 0 and ball.distance(user_paddle.paddle) < 50:
            ball.bounce_x()
            contact_y = (ball.ycor() - user_paddle.paddle.ycor()) * 0.15
            ball.y_move += contact_y

        # score update and reset game
        if ball.xcor() > 380:
            user_score.increase_score()
            ball.reset_pos("USER")
            reset_game()
        elif ball.xcor() < -380:
            cpu_score.increase_score()
            ball.reset_pos("CPU")
            reset_game()

        # check if someone win the match
        if user_score.score == 10:
            messagebox.showinfo("Game Over", "YOU WIN!")
            is_on = False  # Rompe il ciclo principale
            screen.bye()  # Chiude lo schermo solo ora che il gioco è finito
        elif cpu_score.score == 10:
            messagebox.showinfo("Game Over", "CPU WIN!")
            is_on = False
            screen.bye()


# prepare the screen
screen = Screen()
screen.setup(800, 600)
screen.title("My Pong")
screen.bgcolor("black")
screen.tracer(0)

# create the paddles
user_paddle = Paddle(-350)
cpu_paddle = Paddle(350)

# create the ball
ball = BouncingBall()

# listen for keypresses
screen.listen()
screen.onkey(lambda: user_paddle.move("Up"), key="Up")
screen.onkey(lambda: user_paddle.move("Down"), key="Down")
screen.onkey(lambda: cpu_paddle.move("Up"), key="w")
screen.onkey(lambda: cpu_paddle.move("Down"), key="s")

user_score = Scoreboard("USER")
cpu_score = Scoreboard("CPU")

draw_middle_line()

#manage gaming flow
if messagebox.askokcancel("Welcome", "Click OK to begin the game."):
    start_game()
else:
    screen.bye()