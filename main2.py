import turtle
turtle.Screen().bgcolor("Orange")
sc = turtle.Screen()
sc.setup(400,300)

length = 100
size = 3
angle = 360/size

turtle.title("Welcome to Turtle")
pen = turtle.Turtle()
for i in range(size):
    pen.forward(100)
    pen.right(angle)
    i += i

turtle.done()