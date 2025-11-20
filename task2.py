import turtle


class KochSnowflake:

    def __init__(self, order: int, size: int = 300, color: str = "blue"):
        self.order = order
        self.size = size
        self.color = color
        self.window = None
        self.turtle = None

    def _setup_turtle(self) -> None:
        self.window = turtle.Screen()
        self.window.bgcolor("white")
        self.window.title(f"Koch Snowflake (Order: {self.order})")

        self.turtle = turtle.Turtle()
        self.turtle.speed(0)
        self.turtle.color(self.color)

        self.turtle.penup()
        self.turtle.goto(-self.size / 2, self.size / 3)
        self.turtle.pendown()

    def _draw_koch_curve(self, order: int, size: float) -> None:
        if order == 0:
            self.turtle.forward(size)
        else:
            for angle in [60, -120, 60, 0]:
                self._draw_koch_curve(order - 1, size / 3)
                self.turtle.left(angle)

    def draw(self) -> None:
        self._setup_turtle()

        for _ in range(3):
            self._draw_koch_curve(self.order, self.size)
            self.turtle.right(120)

        self.turtle.hideturtle()

    def run(self) -> None:
        print(f"Drawing Koch Snowflake...")
        print(f"  Order: {self.order}")
        print(f"  Size: {self.size}")
        print(f"  Color: {self.color}")

        self.draw()
        self.window.mainloop()


if __name__ == "__main__":
    snowflake = KochSnowflake(order=4, size=300, color="blue")
    snowflake.run()

