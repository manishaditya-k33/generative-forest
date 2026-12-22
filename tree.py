import random
import turtle


def branch(t, length, depth):
    """Draw one branch, then grow two smaller branches from its tip."""
    if depth == 0:
        leaf(t)
        return

    # brown for thick branches, green for the thin twigs
    t.pencolor("#6b4226" if depth > 3 else "#4f7a28")
    t.pensize(depth)          # thinner towards the tips
    t.forward(length)

    left = random.randint(15, 35)
    right = random.randint(15, 35)

    t.left(left)
    branch(t, length * random.uniform(0.65, 0.85), depth - 1)
    t.right(left + right)
    branch(t, length * random.uniform(0.65, 0.85), depth - 1)
    t.left(right)             # face the original direction again

    t.penup()
    t.backward(length)        # go back to where this branch began
    t.pendown()


def leaf(t):
    """Put a small dot of green at the end of a twig."""
    t.dot(random.randint(5, 9), random.choice(["#3a7d2c", "#5a9e32", "#86b83f"]))


def main():
    screen = turtle.Screen()
    screen.title("Generative forest")
    screen.bgcolor("#dff1fb")  # pale sky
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
