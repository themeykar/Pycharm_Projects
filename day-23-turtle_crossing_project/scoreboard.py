from turtle import Turtle

FONT = ("Courier", 24, "normal" )

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.level = 1
        self.hideturtle()
        self.color("black")
        self.penup()
        self.goto(-280, 270)
        self.update_scoreboard()


    def update_scoreboard(self):
        self.clear()
        self.write(f"level {self.level}", False, "left", FONT)


    def update_level(self):
        self.level += 1
        self.clear()
        self.update_scoreboard()


    def game_over(self):
        self.goto(0, 0)
        self.write("GAME OVER!", False, "center", FONT)





