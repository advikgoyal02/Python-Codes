import turtle
t=turtle.Turtle()
t.goto(0,-250)
t.circle(250)
x=0
color=["red","blue","green","yellow"]
y=0
for i in range(4):
    t.home()
    if i==0:
        x=-250
        y=0
    elif i==1:
        x=250
        y=0
    elif i==2:
        x=0
        y=250
    else:
        x=0
        y=-250
    t.goto(x,y)
    t.dot(50,color[i])
    t.home()
    
turtle.done()