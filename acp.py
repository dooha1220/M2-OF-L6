import turtle

# Create a turtle object
t = turtle.Turtle()

# Set the speed (optional)
t.speed(2)

# Number of sides for a square
for _ in range(4):
    t.forward(100)  # Move forward by 100 units
    t.right(90)     # Turn right by 90 degrees

# Keep the window open
turtle.done()
