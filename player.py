from turtle import Turtle


MOVE_DISTANCE = 40

class Player(Turtle):
    def __init__(self, maze):
        super().__init__()
        self.maze = maze
        self.penup()
        self.shape("circle")
        self.color("yellow")
        self.direction = (0, 0)
        self.goto(maze.player_start)

    def move(self, x, y):
        new_x = self.xcor() + x
        new_y = self.ycor() + y
        if (new_x, new_y) not in self.maze.walls:
            self.goto(new_x, new_y)

    def move_forward(self):
        self.move(self.direction[0], self.direction[1])

    def go_up(self):
        self.direction = (0, MOVE_DISTANCE)

    def go_down(self):
        self.direction = (0, - MOVE_DISTANCE)

    def go_right(self):
        self.direction = (MOVE_DISTANCE, 0)

    def go_left(self):
        self.direction = (- MOVE_DISTANCE, 0)
