import turtle
import math
import time
import colorsys

# ---------- Setup ----------
screen = turtle.Screen()
screen.bgcolor("#0a0a12")            # deep near-black with a hint of blue/purple, softer than pure black
screen.setup(width=1000, height=1000)
screen.tracer(0)                     # manual control -> we choose when to redraw
screen.title("For Ayush Ji <3")

line_pen = turtle.Turtle()           # draws the visible traced outline
line_pen.hideturtle()
line_pen.speed(0)
line_pen.penup()
line_pen.pensize(2)

text_pen = turtle.Turtle()           # stamps "I love you" along the outline
text_pen.hideturtle()
text_pen.speed(0)
text_pen.penup()

glow_pen = turtle.Turtle()           # soft ambient sparkles once the heart is complete
glow_pen.hideturtle()
glow_pen.speed(0)
glow_pen.penup()


# ---------- Heart math ----------
def heart_point(angle, scale):
    x = 16 * (math.sin(angle) ** 3) * scale
    y = (13 * math.cos(angle) - 5 * math.cos(2 * angle)
         - 2 * math.cos(3 * angle) - math.cos(4 * angle)) * scale
    return x, y


def shade(base_hue, t_frac):
    """Subtle hue/lightness drift so the traced line has a soft glow."""
    h = base_hue + 0.01 * math.sin(t_frac * 4)
    l = 0.62 + 0.08 * math.sin(t_frac * 6)
    s = 0.8
    r, g, b = colorsys.hls_to_rgb(h, l, s)
    return (r, g, b)


# ---------- Trace one heart layer LIVE: a real pen line + text along it ----------
def draw_heart_layer(scale, text, base_hue, font_size, points=200, text_every=6, delay=0.008):
    start_x, start_y = heart_point(0, scale)
    line_pen.goto(start_x, start_y)
    line_pen.pendown()

    for i in range(1, points + 1):
        t_frac = i / points
        angle = t_frac * (math.pi * 2)
        x, y = heart_point(angle, scale)
        col = shade(base_hue, t_frac)

        line_pen.pencolor(col)
        line_pen.goto(x, y)          # pen is down -> this segment is visibly drawn

        if i % text_every == 0:
            text_pen.color(col)
            text_pen.goto(x, y)
            text_pen.write(text, align="center", font=("Arial", font_size, "bold"))

        screen.update()
        time.sleep(delay)

    line_pen.penup()


# ---------- The heart is sketched live, 3 times, small -> large ----------
layers = [
    (9,  0.93, 6),   # innermost pass, deepest rose
    (12, 0.95, 7),   # middle pass
    (15, 0.97, 8),   # outer pass, softest pink
]

for scale, hue, size in layers:
    draw_heart_layer(scale, "I love you", hue, size)
    time.sleep(0.4)   # short pause between each of the 3 passes


# ---------- Finishing touch: a few soft sparkles drift around the finished heart ----------
def gentle_sparkles(cycles=90):
    sparkle_spots = []
    for k in range(14):
        angle = (k / 14) * math.pi * 2
        # scatter sparkles just outside the heart's outer edge
        x, y = heart_point(angle, 16.5)
        sparkle_spots.append((x, y, angle))

    for step in range(cycles):
        glow_pen.clear()
        for (x, y, angle) in sparkle_spots:
            twinkle = 0.5 + 0.5 * math.sin(step * 0.15 + angle * 3)
            if twinkle > 0.55:
                l = 0.75 + 0.2 * twinkle
                r, g, b = colorsys.hls_to_rgb(0.95, min(l, 0.95), 0.6)
                glow_pen.color((r, g, b))
                glow_pen.goto(x, y)
                glow_pen.dot(4 + 3 * twinkle)
        screen.update()
        time.sleep(0.03)

    glow_pen.clear()
    screen.update()


gentle_sparkles()

screen.update()
screen.exitonclick()   # click anywhere on the window to close