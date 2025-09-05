# w-forward
# s-backward
# a-left
# d-right
#c-clear drawing and put turtle in centre
from turtle import Turtle,Screen
mickey=Turtle()
mickey.speed("fastest")
screen=Screen()

def forward():
    mickey.forward(10)
def backward():
    mickey.backward(10)
def left():
    mickey.left(10)
def right():
    mickey.right(10)
def clear_screen():
    mickey.clear()
    mickey.reset()



screen.listen()
screen.onkey(key="w",fun=forward)
screen.onkey(key="s",fun=backward)
screen.onkey(key="a",fun=left)
screen.onkey(key="d",fun=right)
screen.onkey(key="c",fun=clear_screen)

screen.exitonclick()