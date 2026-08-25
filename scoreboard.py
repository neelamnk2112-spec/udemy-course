from turtle import Turtle
class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.penup()
        self.hideturtle()
        self.r_Score = 0
        self.l_Score = 0
        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()
        self.goto(100, 200)
        self.write(self.r_Score, align="center", font=("Courier", 60, "normal"))
        self.goto(-100, 200)
        self.write(self.l_Score, align="center", font=("Courier", 60, "normal"))

    def l_score(self):
       # self.clear()
        self.l_Score = self.l_Score + 1
        self.update_scoreboard()

    def r_score(self):
        #self.clear()
        self.r_Score = self.r_Score + 1
        self.update_scoreboard()
