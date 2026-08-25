from turtle import Turtle
class Paddle(Turtle):
    def __init__(self, xcor,ycor):
        super().__init__()
        self.shape("square")
        self.color("white")
        self.penup()
        self.shapesize(stretch_wid=5, stretch_len=1)
        self.teleport(xcor,ycor)
        self.y_cord = 0

    def move_up(self):

        self.y_cord = self.y_cord + 40
        if self.y_cord < 295 :
            self.goto(self.xcor(),self.y_cord)

    def move_down(self):
        self.y_cord = self.y_cord - 40
        if self.y_cord > -295 :
            self.goto(self.xcor(),self.y_cord)


