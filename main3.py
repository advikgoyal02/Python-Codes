import turtle
import time
t=turtle.Turtle()
t.pensize(0)
turtle.title("Hexagon")

for i in range(6):
   t.pendown()
   t.backward(100)
   time.sleep(1)
   t.forward(100)
   t.penup()
   t.left(60)
   t.backward(100)


turtle.done()