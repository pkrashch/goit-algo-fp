import turtle

def draw_pythagoras_tree(t, branch_len, level):
    """
    Recursively draws a linear Pythagoras tree (Fractal Tree).
    """
    # Base case: stop recursion when level reaches 0
    if level == 0:
        return

    # 1. Draw the current branch (the 'trunk' or 'segment')
    t.forward(branch_len)

    # 2. Left Branch
    t.left(45) # Angle for the left split
    # Recursive call with reduced length and decreased level
    draw_pythagoras_tree(t, branch_len * 0.7, level - 1)
    t.right(45) # Return to original orientation

    # 3. Right Branch
    t.right(45) # Angle for the right split
    # Recursive call with reduced length and decreased level
    draw_pythagoras_tree(t, branch_len * 0.7, level - 1)
    t.left(45) # Return to original orientation

    # 4. Move back to the starting point of this branch
    t.backward(branch_len)

def main():
    # Screen setup
    screen = turtle.Screen()
    screen.setup(width=800, height=800)
    screen.title("Linear Pythagoras Tree")
    
    # Turtle setup
    t = turtle.Turtle()
    t.speed(0)      # Fastest drawing speed
    t.color("brown")
    t.left(90)      # Face the turtle upwards
    t.penup()
    t.goto(0, -250) # Start from the bottom-center
    t.pendown()

    # User input for recursion level
    try:
        level = int(turtle.textinput("Input", "Enter recursion level (recommended 7-10):"))
    except (TypeError, ValueError):
        level = 7 # Default level if input is invalid

    # Initial call to the recursive function
    draw_pythagoras_tree(t, 100, level)

    # Finish
    print("Drawing completed.")
    screen.mainloop()

if __name__ == "__main__":
    main()