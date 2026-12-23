import random


# sky colour and leaf colours for each season (an empty list means bare branches)
SEASONS = {
    "spring": ("#dff1fb", ["#f7a8c4", "#ffc9dc", "#86b83f"]),
    "summer": ("#cdeaf7", ["#3a7d2c", "#5a9e32", "#86b83f"]),
    "autumn": ("#fbeedc", ["#d9641e", "#b8361f", "#e8a21a"]),
    "winter": ("#dfe6ee", []),
}


def branch(t, length, depth, leaves):
    """Draw one branch, then grow two smaller branches from its tip."""
    if depth == 0:
        if leaves:
            leaf(t, leaves)
        return

    # darker brown for thick branches, lighter for thin twigs
    t.pencolor("#6b4226" if depth > 3 else "#7a5a3a")
    t.pensize(depth)          # thinner towards the tips
    t.forward(length)

    left = random.randint(15, 35)
    right = random.randint(15, 35)

    t.left(left)
    branch(t, length * random.uniform(0.65, 0.85), depth - 1, leaves)
    t.right(left + right)
    branch(t, length * random.uniform(0.65, 0.85), depth - 1, leaves)
    t.left(right)             # face the original direction again

    t.penup()
    t.backward(length)        # go back to where this branch began
    t.pendown()


def leaf(t, colours):
    """Put a small coloured dot at the end of a twig."""
    t.dot(random.randint(5, 9), random.choice(colours))


def main():
    import turtle
    season = input("Season (spring, summer, autumn, winter): ").strip().lower()
    if season not in SEASONS:
        print("Unknown season, so showing summer.")
        season = "summer"
    sky, leaves = SEASONS[season]

    screen = turtle.Screen()
    screen.title("Generative forest")
    screen.bgcolor(sky)
    screen.tracer(20)         # redraw every 20 steps so it grows quickly

    t = turtle.Turtle()
    t.hideturtle()
    t.left(90)                # point upwards
    t.penup()
    t.goto(0, -250)
    t.pendown()

    branch(t, 110, 9, leaves)

    screen.update()
    turtle.done()


if __name__ == "__main__":
    main()
