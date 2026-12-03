import math
import turtle as t
def heart1(M):

    return 15*math.sin(M)**3

def heart2(M):

    return 12*math.cos(M)-5*\
    math.cos(2*M)-2*\
    math.cos(3*M)-\
    math.cos(4*M)

t.speed(0)
t.bgcolor("black")

for i in range (380):
    t.goto(heart1(i)*18, heart2(i)*18)
    for j in range(1):
        t.color("red")
        t.goto(0,0)
t.done()
