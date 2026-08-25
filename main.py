from turtle import  Screen
import time


from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard
scoreboard = Scoreboard()

screen = Screen()
screen.setup(width=800, height=600)
screen.bgcolor("black")
screen.title("Pong")
canvas = screen.getcanvas()
root = canvas.winfo_toplevel()
root.resizable(False, False) # Disables both width and height resizing



screen.tracer(0)


r_paddle = Paddle(350,0)
l_paddle = Paddle(-350,0)
ball = Ball()


screen.listen()
screen.onkey(r_paddle.move_up, "Up")
screen.onkey(r_paddle.move_down, "Down")
screen.onkey(l_paddle.move_up, "W".lower())
screen.onkey(l_paddle.move_down, "S".lower())



game_is_on = True
while game_is_on:
    time.sleep(ball.move_speed)
    screen.update()
    ball.move()
    if ball.ycor() > 295 or ball.ycor() < -295:
        ball.bounce_y()
    if (ball.xcor() > 330 or ball.xcor() < -330) and (ball.distance(r_paddle) < 60 or ball.distance(l_paddle) < 60):

        ball.bounce_x()

    if ball.xcor() > 400 : # right paddle misses

        ball.home()
        ball.bounce_x()
        scoreboard.l_score()

    if ball.xcor() < -400: # left paddle misses
        ball.home()
        ball.bounce_x()
        scoreboard.r_score()

















screen.exitonclick()