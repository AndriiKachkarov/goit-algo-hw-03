import turtle

# Define the initial side length for the snowflake
INITIAL_SIZE = 400

# Constants for a equilateral triangle
SQRT_3 = 3**0.5


def koch_curve(t, order, size):
    """
    Draws a Koch curve of a given order and size using recursion.

    :param t: The turtle object used for drawing.
    :param order: The current level of recursion (fractal complexity).
    :param size: The length of the line segment at order 0.
    """
    # Base Case: If the order is 0, just draw a straight line.
    if order == 0:
        t.forward(size)
    # Recursive Step: If order > 0, replace the line with four smaller line segments
    # and turns (60 degrees left, 120 degrees right, 60 degrees left).
    else:
        # Each new segment length is 1/3 of the current segment size.
        new_size = size / 3.0
        new_order = order - 1

        koch_curve(t, new_order, new_size)
        t.left(60)
        koch_curve(t, new_order, new_size)
        t.right(120)
        koch_curve(t, new_order, new_size)
        t.left(60)
        koch_curve(t, new_order, new_size)


def draw_koch_snowflake(order, size):
    """
    Draws the full Koch Snowflake (three joined Koch curves).

    :param order: The overall level of recursion for the snowflake.
    :param size: The length of the side of the initial equilateral triangle.
    """
    screen = turtle.Screen()
    screen.setup(width=800, height=800)
    screen.title(f"Koch Snowflake - Order {order}")
    t = turtle.Turtle()
    t.speed("fastest")
    t.hideturtle()

    # Move the turtle to the starting position for better viewing
    t.penup()

    # Size is the side length of the initial triangle
    side_length = size

    # The calculated X-coordinate for the starting position
    start_x_coordinate = -side_length / 2.0

    # The calculated Y-coordinate for the starting position
    # This is equivalent to 1/3 of the triangle's height when the triangle is
    # point-up
    start_y_coordinate = side_length / (2 * SQRT_3)

    t.goto(start_x_coordinate, start_y_coordinate)

    t.pendown()

    # Draw the three sides of the snowflake, each is a Koch curve
    for _ in range(3):
        koch_curve(t, order, size)
        # Turn 120 degrees right to start the next side of the triangle
        t.right(120)

    # Keep the window open until the user clicks
    screen.mainloop()


def get_user_input():
    """
    Prompts the user for the recursion level and validates the input.
    """
    while True:
        try:
            level = int(input("Enter the recursion level (e.g., 1 to 5): "))
            if level < 0:
                print("Please enter a non-negative integer.")
            else:
                return level
        except ValueError:
            print("Invalid input. Please enter an integer.")


if __name__ == "__main__":

    recursion_level = get_user_input()

    print(f"Drawing Koch Snowflake of Order {recursion_level}...")

    draw_koch_snowflake(recursion_level, INITIAL_SIZE)

    print("Drawing complete!")
