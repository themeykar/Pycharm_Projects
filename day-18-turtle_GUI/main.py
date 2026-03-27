from turtle import Turtle, Screen

tim = Turtle()
# tim.shape("turtle")
# tim.color("orchid2")

# using for loop to make in repeat

# for _ in range(4):
#     tim.forward(100)
#     tim.right(90)


#second challenge
# draw a dashed line by 15 steps
# for _ in range(15):
#     tim.forward(10)
#     tim.penup()
#     tim.forward(10)
#     tim.pendown()

def draw_cha():
    for _ in range(3):
        tim.color("orchid2")
        tim.forward(100)
        tim.right(120)

    for _ in range(4):
        tim.color("coral")
        tim.forward(100)
        tim.right(90)

    for _ in range(5):
        tim.color("red")
        tim.forward(100)
        tim.right(72)

    for _ in range(6):
        tim.color("azure4")
        tim.forward(100)
        tim.right(60)

    for _ in range(7):
        tim.color("blue1")
        tim.forward(100)
        tim.right(51.43)

    for _ in range(8):
        tim.color("green2")
        tim.forward(100)
        tim.right(45)

    for _ in range(9):
        tim.color("magenta")
        tim.forward(100)
        tim.right(40)

    for _ in range(10):
        tim.color("yellow2")
        tim.forward(100)
        tim.right(36)

draw_cha()













screen = Screen()
screen.exitonclick()