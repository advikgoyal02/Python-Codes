import turtle
import time
t=turtle.Turtle()
x=0
for _ in range(250):
    x+=1
    t.setheading(x)
    t.forward(1) 
    t.fillcolor("red")

print(t.setpos(0,0))
turtle.done()