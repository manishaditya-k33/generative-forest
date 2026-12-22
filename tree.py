import random
import turtle


def branch(t, length, depth):
    """Draw one branch, then grow two smaller branches from its tip."""
    if depth == 0:
        return

    t.pensize(depth)          # thinner towards the tips
    t.forward(length)

    left = random.randint(15, 35)
    right = random.randint(15, 35)

    t.left(left)
    branch(t, length * 0.75, depth - 1)
    t.right(left + right)
    branch(t, length * 0.75, depth - 1)
    t.left(right)             # face the original direction again

    t.penup()
    t.backward(length)        # go back to where this branch began
    t.pendown()


def main():
    screen = turtle.Screen()
    screen.title("Generative forest")
    screen.tracer(20)         # redraw every 20 steps so it grows quickly

    t = turtle.Turtle()
    t.hideturtle()
    t.left(90)                # point upwards
    t.penup()
    t.goto(0, -250)
    t.pendown()

    branch(t, 110, 9)

    screen.update()
    turtle.done()


if __name__ == "__main__":
    main()
