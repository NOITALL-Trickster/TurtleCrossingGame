import time
from turtle import Screen

from scoreboard import Scoreboard
from player import Player
from game_manager import GameManager

screen = Screen()
screen.bgcolor("black")
screen.setup(width=600, height=600)
screen.tracer(0)

is_game_on = True
player_turt = Player()
game_manager = GameManager()
scoreboard = Scoreboard()

screen.listen()

screen.onkeypress(player_turt.move_up, "Up")
screen.onkeypress(player_turt.move_down, "Down")
game_manager.start_game()
while is_game_on:
    screen.update()
    time.sleep(0.1)
    scoreboard.write_level(game_manager.level)
    if player_turt.ycor() > 280:
        scoreboard.game_won()
        screen.update()
        time.sleep(2)
        scoreboard.reset()
        player_turt.reset()
        game_manager.reset_spawn()
        game_manager.level += 1
        game_manager.speed += 2
    for car in game_manager.cars:
        if car.check_collision(player_turt):
            scoreboard.game_over()
            screen.update()
            time.sleep(2)
            scoreboard.reset()
            player_turt.reset()
            game_manager.reset_spawn()
            game_manager.level = 1
        if car.xcor() < -310:
            car.destroy()
            game_manager.car_count -= 1
            game_manager.cars.remove(car)

    if game_manager.car_count < 2:
        game_manager.start_spawn()
    game_manager.move_car()


