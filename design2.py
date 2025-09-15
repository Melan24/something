from turtle import *
import colorsys

bgcolor("black")
tracer(100)
def drawShape():
    h = 0
    n = 8
    for i in range(150):
        myColor = colorsys.hsv_to_rgb(h, 1, 1)
        h +=1/n
        up()
        goto(0, 0)
        down()
        color("black")
        pensize(1)
        rt(123)
        circle(i, 4)
        lt(10)
        fd(i * 3)
        for j in range(i):
            color (myColor) 
            fillcolor ("black")
            begin_fill()
            rt (94)
            circle(j, 297, steps=1)
            end_fill()

drawShape()
done()  