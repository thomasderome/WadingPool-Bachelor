import turtle

def draw_spirale():
    turtle.speed(10)
    c=5
    for i in range(100):
        turtle.forward(40)
        turtle.left(c)
        c+=0.5
        
draw_spirale()
input('')