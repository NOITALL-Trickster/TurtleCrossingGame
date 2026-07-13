from turtle import Turtle

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.penup()
        self.reset()

    def write_level(self, level):
        self.clear()
        self.write(f"Level: {level}", align="left", font=("Courier", 10, "normal"))

    def game_over(self):
        self.clear()
        self.goto(0,0)
        self.write("Game Over", align="center", font=("Courier", 20, "normal"))

    def game_won(self):
        self.clear()
        self.goto(0,0)
        self.write("Game Won", align="center", font=("Courier", 20, "normal"))

    def reset(self):
        self.goto(-230, 230)
