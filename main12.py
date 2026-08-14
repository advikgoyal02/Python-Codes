import turtle
import time
t=turtle.Turtle()
t.goto(150,150)
for i in range(6):
    t.forward(300)
    t.right(60)
    dot_color=["red","blue","green","yellow","orange","purple"]
    t.dot(20,dot_color[i])
t.done()