import turtle as t
from turtle import Turtle, Screen
import random
# this is the turtle racing game where the user will place a bet on a particular color of the turtle and the turtle will start from the same starting point and then randomly it will move forward and the turtle who will make it to the finish line first will win the race if the user bet was correct then he/she won or else he/she lost 
screen = Screen()

screen.setup(width=500,height=400)
is_game_on = False
user_bet = screen.textinput(title="Make You Bet" , prompt="Enter the color of the turtle you want to place the bet on : ")
colors = ["red" , "orange" , "green" , "yellow" , "blue" , "purple"]
all_turtles = []
y_position = [-70,-40,-10,15,40,70]
for turtle_index in range(0,6):
        new_turtle = Turtle(shape="turtle")
        new_turtle.color(colors[turtle_index])
        new_turtle.penup()
        new_turtle.goto(-230,y_position[turtle_index])
        all_turtles.append(new_turtle)

if user_bet:
    is_game_on= True

while is_game_on:
    for turtles in all_turtles:
        if turtles.xcor()>230:
             is_game_on = False
             winning_color = turtles.pencolor()
             if winning_color==user_bet:
                  print(f"You have won! The {winning_color} turtle is the winner")
             else:
                  print(f"You have Lost! The {winning_color} turtle is the winner")
                       
        random_moving = random.randint(0,10)        
        turtles.forward(random_moving)
        



screen.exitonclick()