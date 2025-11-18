import turtle as t
from turtle import Screen
import random

tim = t.Turtle()
t.colormode(255)

def random_color():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    return (r, g, b)

tim.speed("fastest")

def draw_spirograph(size_of_gap):
    for _ in range(int(360 / size_of_gap)):
        tim.color(random_color())
        tim.circle(100)
        tim.setheading(tim.heading() + size_of_gap)


draw_spirograph(5)









# tim = Turtle()
# # timmy_the_turtle.shape("turtle")
# # timmy_the_turtle.color("red")
# # timmy_the_turtle.forward(100)
#
# # for _ in range(4):
# #     timmy_the_turtle.forward(100)
# #     timmy_the_turtle.right(90)
# #
# #
# # import heroes
# # print(heroes.gen())
#
# # for _ in range(15):
# #     timmy.forward(10)
# #     timmy.penup()
# #     timmy.forward(10)
# #     timmy.pendown()
#
#
# def draw_shape(num_sides):
#     angle = 360 / num_sides
#     for _ in range(num_sides):
#         tim.forward(100)
#         tim.right(angle)
#
# for shape_side_n in range(3, 11):
#     draw_shape(shape_side_n)






screen = Screen()
screen.exitonclick()