import turtle

def draw_polygon(sides: int = 3, scale: int = 100):
    for i in range(sides):
        turtle.forward(scale)
        turtle.left(360/sides)

draw_polygon(6, 200)
input('')