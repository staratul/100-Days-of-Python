# from types import new_class
#
# import colorgram
#
# rgb_colors = []
# colors = colorgram.extract('image.jpg', 48)
#
# for color in colors:
#     r = color.rgb.r
#     g = color.rgb.g
#     b = color.rgb.b
#     new_color = (r, g, b)
#     rgb_colors.append(new_color)
#
#
# print(rgb_colors)

import turtle as turtle_module
import random

turtle_module.colormode(255)
tim = turtle_module.Turtle()
tim.speed("fastest")
tim.penup()
tim.hideturtle()
color_list = [(252, 251, 247), (239, 251, 248), (165, 7, 28), (252, 244, 248), (245, 220, 62), (170, 85, 34), (26, 48, 72), (204, 153, 13), (236, 243, 249), (47, 101, 168), (199, 174, 70), (112, 163, 215), (216, 117, 163), (40, 35, 25), (133, 68, 102), (103, 12, 81), (97, 188, 156), (52, 99, 77), (33, 52, 45), (235, 169, 195), (8, 53, 127), (104, 94, 188), (185, 186, 213), (183, 7, 5), (41, 71, 76), (173, 101, 114), (40, 73, 70), (187, 101, 83), (236, 172, 161), (164, 206, 190), (68, 66, 54), (110, 140, 129), (161, 201, 220), (85, 143, 167), (238, 209, 17)]

tim.setheading(225)
tim.forward(300)
tim.setheading(0)
number_of_dots = 100

for dot_count in range(1, number_of_dots + 1):
    tim.dot(20, random.choice(color_list))
    tim.forward(50)

    if dot_count % 10 == 0:
        tim.setheading(90)
        tim.forward(50)
        tim.setheading(180)
        tim.forward(500)
        tim.setheading(0)

screen = turtle_module.Screen()
screen.exitonclick()
