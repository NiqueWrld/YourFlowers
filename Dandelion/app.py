import turtle
import random

t = turtle.Turtle()
s = turtle.Screen()

s.setup(width=1.0, height=1.0)
s.bgcolor("#262626")
t.speed(0)
t.hideturtle()

# Draw the stem
t.pencolor("#228B22")
t.pensize(3)
t.penup()
t.goto(0, -200)
t.pendown()
t.setheading(90)
t.forward(200)

# Draw the dandelion puff (seed head)
def draw_seed(length):
    """Draw a single dandelion seed with fluffy end"""
    t.pensize(1)
    t.forward(length)
    # Draw the fluffy part at the end
    t.pensize(2)
    for _ in range(3):
        t.forward(8)
        t.backward(8)
        t.right(45)
    for _ in range(3):
        t.left(45)
    t.backward(length)

# Position for the seed head
t.penup()
t.goto(0, 0)
t.pendown()

# Draw many seeds radiating outward
colors = ["white", "#FFFAF0", "#F5F5DC", "#FFFFCC"]
num_seeds = 36

for i in range(num_seeds):
    t.pencolor(random.choice(colors))
    angle = i * (360 / num_seeds)
    t.setheading(angle)
    length = random.randint(60, 100)
    draw_seed(length)

# Draw some floating seeds
t.penup()
floating_seeds = [(150, 100), (-120, 150), (100, 180), (-80, 80), (180, 50)]

for x, y in floating_seeds:
    t.goto(x, y)
    t.pencolor(random.choice(colors))
    t.pendown()
    t.setheading(random.randint(0, 360))
    draw_seed(30)
    t.penup()

s.exitonclick()
turtle.done()
