import pandas as pd
import turtle

# Set up the screen
screen = turtle.Screen()
screen.title("US STATE GAME")
image = "blank_states_img.gif"
screen.addshape(image)

# Use a turtle just to display the background image
bg_turtle = turtle.Turtle()
bg_turtle.shape(image)
bg_turtle.penup()  # Prevent it from drawing
bg_turtle.goto(0, 0)  # Center the background
bg_turtle.stamp()  # Stamp the image so it doesn't move

# Create a new turtle to write the state names
writer = turtle.Turtle()
writer.hideturtle()
writer.penup()

# Load state data
correct_answer = 0
data = pd.read_csv("50_states.csv")
guessed_states = []
is_game_on = True

while is_game_on:
    answer_state = screen.textinput(title=f"{correct_answer}/50 States Correct", prompt="What's another state's name?")
    if not answer_state:
        continue
    if answer_state.lower() == 'exit':
        is_game_on = False
    for state in data.state:
            if answer_state.lower() == state.lower() and state not in guessed_states:
                guessed_states.append(answer_state.title())
                correct_answer += 1
                x = int(data[data.state == state].x)
                y = int(data[data.state == state].y)
                writer.goto(x, y)
                writer.write(answer_state.title(), align="center", font=("Arial", 10, "normal"))
                if correct_answer == 50:
                     is_game_on = False
                     print("Congratulations! You've guessed all the states!")
    with open("guessed_states.csv", "w") as file:
        for state in guessed_states:
            file.write(f"{state}\n")

turtle.mainloop()
