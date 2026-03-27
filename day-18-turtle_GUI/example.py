from turtle import Turtle, Screen
import random
t = Turtle()


#
# tim = t.Turtle()
# import villains


# import heroes
# print(heroes.gen())

# third challenge

colors = ["azure", "SpringGreen", "gold", "yellow", "orchid", "peru", "aquamarine", "HotPink"]



def draw_shape(num_sides):
    angle = 360 / num_sides
    for _ in range (num_sides):
        t.forward(100)
        t.right(angle)


for shape_side_n in range(3, 11):
    t.color(random.choice(colors))
    draw_shape(shape_side_n)








screen = Screen()
screen.exitonclick()