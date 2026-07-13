from turtle import Turtle

MOVEMENT_SPEED = 10

class Player(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("turtle")
        self.color("green")
        self.penup()
        self.left(90)
        self.reset()

    def reset(self):
        self.goto(0, -280)

    def move_up(self):
        self.forward(MOVEMENT_SPEED)

    def move_down(self):
        self.backward(MOVEMENT_SPEED)