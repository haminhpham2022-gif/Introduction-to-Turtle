import turtle
sc = turtle.Screen()
sc.setup(400,300)

turtle.title("Welcome to Turtle")
pen = turtle.Turtle()

for i in range(2):
    pen.forward(150)
    pen.right(90)
    pen.forward(50)
    pen.right(90)

turtle.done()