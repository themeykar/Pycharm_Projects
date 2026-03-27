import random
import turtle
from turtle import Turtle, Screen

tim = Turtle()
turtle.colormode(255)


# generate a random walk

def random_color():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    my_color = (r, g, b)
    return my_color


# colors = ["azure", "SpringGreen", "gold", "yellow", "orchid", "peru", "aquamarine", "HotPink"]
# direction = [0, 90, 180, 270]
# tim.pensize(10)
# tim.speed(0)
#
# for _ in range(300):
#     tim.color(random_color())
#     tim.forward(30)
#     tim.setheading(random.choice(direction))


def tilt_circle(gap_size):
    for _ in range(int(360 / gap_size)):
        tim.pensize(2)
        tim.speed(0)
        tim.color(random_color())
        tim.circle(100)
        tim.setheading(tim.heading() + gap_size)

tilt_circle(5)
















screen = Screen()
screen.exitonclick()