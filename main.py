from turtle import Screen
from maze import Maze
from player import Player
import time


screen = Screen()
screen.setup(width=620, height=660)
screen.bgcolor("black")
screen.title("Pac-Man")
screen.tracer(0)
maze = Maze()
player = Player(maze)

screen.listen()
screen.onkey(player.go_up, "w")
screen.onkey(player.go_down, "s")
screen.onkey(player.go_right, "d")
screen.onkey(player.go_left, "a")

game_is_on = True
while game_is_on:
    time.sleep(0.30)
    player.move_forward()
    screen.update()



screen.exitonclick()
