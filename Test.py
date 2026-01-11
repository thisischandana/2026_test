import turtle as t
import random

print("Executing")

a = 10
b = 20

tim = t.Turtle()
colour = ['red',
          'green',
          'blue', ]
def draw_shapes(num_sides):
    angle = 360 / num_sides
    for i in range(num_sides):
        tim.forward(100)
        tim.right(angle)


for i in range(3, 10):
    tim.color(random.choice(colour))
    draw_shapes(i)

