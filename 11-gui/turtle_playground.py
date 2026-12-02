"""
Turtle Event Playground
-----------------------
A small event-driven demo using only the Python standard library.

Controls
    Up / Down arrows : move forward / backward
    Left / Right     : turn left / right
    Space            : lift or lower the pen
    c                : cycle to the next color
    x                : clear the drawing
    q                : quit
    Mouse click      : send the turtle to the clicked point

Concepts illustrated
    - Event handlers (key presses, mouse clicks) registered as callbacks
    - A timer event (ontimer) that fires repeatedly
    - OOP: Painter extends turtle.Turtle; RainbowPainter extends Painter
    - The event loop (screen.mainloop) that waits for events
"""
import turtle

COLORS = ["black", "red", "orange", "green", "blue", "purple"]
STEP = 20      # pixels moved per key press
ANGLE = 15     # degrees turned per key press


class Painter(turtle.Turtle):
    """A Turtle that knows how to respond to user events."""

    def __init__(self):
        super().__init__(shape="turtle")
        self.color_index = 0
        self.speed(0)
        self.pensize(3)
        self.apply_color()

    def apply_color(self):
        self.color(COLORS[self.color_index])

    def next_color(self):
        self.color_index = (self.color_index + 1) % len(COLORS)
        self.apply_color()

    # --- event handlers -------------------------------------------------
    def move_forward(self):
        self.forward(STEP)

    def move_backward(self):
        self.backward(STEP)

    def turn_left(self):
        self.left(ANGLE)

    def turn_right(self):
        self.right(ANGLE)

    def toggle_pen(self):
        if self.isdown():
            self.penup()
        else:
            self.pendown()

    def go_to_click(self, x, y):
        self.goto(x, y)

    def clear_drawing(self):
        self.clear()


class RainbowPainter(Painter):
    """Same turtle, but it changes color on every step (inheritance demo)."""

    def move_forward(self):
        self.next_color()
        super().move_forward()

    def go_to_click(self, x, y):
        self.next_color()
        return super().go_to_click(x, y)


def main():
    screen = turtle.Screen()
    screen.setup(700, 500)
    screen.title("Turtle Event Playground")

    # Swap in RainbowPainter() to show inheritance and overriding.
    painter = Painter()

    # Register event handlers (callbacks), just like tkinter bindings.
    screen.onkey(painter.move_forward, "Up")
    screen.onkey(painter.move_backward, "Down")
    screen.onkey(painter.turn_left, "Left")
    screen.onkey(painter.turn_right, "Right")
    screen.onkey(painter.toggle_pen, "space")
    screen.onkey(painter.next_color, "c")
    screen.onkey(painter.clear_drawing, "x")
    screen.onkey(screen.bye, "q")
    screen.onclick(painter.go_to_click)

    # Timer event: runs every 200 ms and reschedules itself.
    def update_title():
        x, y = painter.position()
        pen = "down" if painter.isdown() else "up"
        screen.title(f"Turtle Playground | x={x:.0f} y={y:.0f} | pen {pen}")
        screen.ontimer(update_title, 200)

    update_title()
    screen.listen()      # required so the window receives key events
    screen.mainloop()    # the event loop: waits for events, calls handlers


if __name__ == "__main__":
    main()
