from turtle import Turtle
from random import choice

COLORS = ["red", "orange", "yellow", "green", "blue", "violet", "purple", "pink", "brown", "white"]
is_game_on = True

class Car(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("square")
        self.shapesize(1,2)
        self.color(choice(COLORS))
        self.left(180)
        self.car_speed = 20
        self.penup()

    def spawn_car(self, position1, position2):
        self.goto(position1, position2)

    def move_car(self):
        self.forward(self.car_speed)

    def check_collision(self, target):
        if self.distance(target) < 20:
            return True
        return False

    def destroy(self):
        self.clear()
        self.hideturtle()
