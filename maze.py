from turtle import Turtle

CELL_SIZE = 40
WALL_COLOR = "#2138df"

MAZE = [
    "###############",
    "#.............#",
    "#.###.#.###.#.#",
    "#o#...#.....#o#",
    "#.#.#####.#.#.#",
    "#.............#",
    "###.#.G.G.#.###",
    "#...#.....#...#",
    "#.#.#######.#.#",
    "#.............#",
    "#.###.#.#.###.#",
    "#o....P......o#",
    "###############"
]


class Maze(Turtle):

    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.penup()
        self.shape("square")
        self.color(WALL_COLOR)
        self.shapesize(2, 2)

        self.walls = set()
        self.draw_maze()

    def draw_maze(self):
        for row, line in enumerate(MAZE):
            for col, cell in enumerate(line):

                x = -280 + col * CELL_SIZE
                y = 240 - row * CELL_SIZE

                if cell == "#":
                    self.goto(x, y)
                    self.stamp()
                    self.walls.add((x, y))
                elif cell == "P":
                    self.player_start = (x, y)
