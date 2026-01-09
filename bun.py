import turtle

t = turtle.Turtle()
t.speed(3)

# Function to draw rectangle
def rectangle(color):
    t.begin_fill()
    t.fillcolor(color)
    for _ in range(2):
        t.forward(300)
        t.right(90)
        t.forward(60)
        t.right(90)
    t.end_fill()

# Draw saffron
rectangle("orange")

# Move down
t.right(90)
t.forward(60)
t.left(90)

# Draw white
rectangle("white")

# Move down
t.right(90)
t.forward(60)
t.left(90)

# Draw green
rectangle("green")

# Draw Ashoka Chakra
t.penup()
t.goto(150, -90)
t.setheading(0)
t.pendown()
t.color("blue")
t.circle(25)

t.hideturtle()
turtle.done()
