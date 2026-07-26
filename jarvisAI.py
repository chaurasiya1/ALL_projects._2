import turtle

# Define two 2x2 matrices
matrix_a = [[1, 2], [3, 4]]
matrix_b = [[5, 6], [7, 8]]

# Calculate the sum using list comprehension
result_matrix = [
    [matrix_a[i][j] + matrix_b[i][j] for j in range(len(matrix_a[0]))]
    for i in range(len(matrix_a))
]


# Function to draw a text label at a specific coordinate
def draw_text(t, x, y, text):
  t.penup()
  t.goto(x, y)
  t.pendown()
  t.write(text, align="center", font=("Arial", 16, "bold"))


# Function to draw a box cell
def draw_box(t, x, y, size=50):
  t.penup()
  t.goto(x, y)
  t.pendown()
  for _ in range(4):
    t.forward(size)
    t.right(90)


# Setup turtle screen
screen = turtle.Screen()
screen.title("Matrix Addition Visualization")
screen.bgcolor("white")

pen = turtle.Turtle()
pen.speed(0)
pen.hideturtle()

# Draw Matrix A
draw_text(pen, -190, 80, "Matrix A")
for i in range(2):
  for j in range(2):
    x = -240 + (j * 60)
    y = 40 - (i * 60)
    draw_box(pen, x, y, 50)
    draw_text(pen, x + 25, y - 35, str(matrix_a[i][j]))

# Draw '+' sign
draw_text(pen, -90, 10, "+")

# Draw Matrix B
draw_text(pen, 10, 80, "Matrix B")
for i in range(2):
  for j in range(2):
    x = -40 + (j * 60)
    y = 40 - (i * 60)
    draw_box(pen, x, y, 50)
    draw_text(pen, x + 25, y - 35, str(matrix_b[i][j]))

# Draw '=' sign
draw_text(pen, 110, 10, "=")

# Draw Result Matrix
draw_text(pen, 210, 80, "Result")
for i in range(2):
  for j in range(2):
    x = 160 + (j * 60)
    y = 40 - (i * 60)
    draw_box(pen, x, y, 50)
    draw_text(pen, x + 25, y - 35, str(result_matrix[i][j]))

turtle.done()
