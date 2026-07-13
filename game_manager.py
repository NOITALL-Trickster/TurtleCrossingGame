import time
from car import Car
from random import randint

SPAWN_AREA_X = (300, 600)
SPAWN_AREA_Y = (0, 230)

class GameManager:
    def __init__(self):
        self.cars = []
        self.level = 1
        self.car_count = 0
        self.speed = 20
        pass

    def start_game(self):
        car_count = self.level * 8
        for _ in range(car_count):
            random_x = randint(0, 300)
            random_y = randint(SPAWN_AREA_Y[0], SPAWN_AREA_Y[1])
            rand_x_b = randint(0, 1)
            rand_y_b = randint(0, 1)
            if rand_x_b == 0:
                random_x *= -1
            if rand_y_b == 0:
                random_y *= -1
            car = Car()
            car.car_speed = self.speed
            car.spawn_car(random_x, random_y)
            self.car_count += 1
            self.cars.append(car)


    def start_spawn(self):
        car_count = int(self.level * 10 * 0.5)
        for _ in range(car_count):
            random_x = randint(SPAWN_AREA_X[0], SPAWN_AREA_X[1])
            random_y = randint(SPAWN_AREA_Y[0], SPAWN_AREA_Y[1])
            rand_y_b = randint(0, 1)
            if rand_y_b == 0:
                random_y *= -1
            car = Car()
            car.car_speed = self.speed
            car.spawn_car(random_x, random_y)
            self.car_count += 1
            self.cars.append(car)

    def move_car(self):
        for car in self.cars:
            car.move_car()

    def reset_spawn(self):
        for car in self.cars:
            car.destroy()
            self.cars.remove(car)
        self.car_count = 0
        self.level = 1
        self.speed = 20

