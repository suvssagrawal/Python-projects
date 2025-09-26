from turtle import Turtle
SNAKE_POSITION = [ 0 ,-20,-40 ]
MOVE_POSITION = 20
UP = 90
DOWN = 270
LEFT= 180
RIGHT = 0
class Snake:
    def __init__(self):
        self.snakes_number = []
        self.create_snake()
        self.head = self.snakes_number[0]

    def create_snake(self):
        for position in range(0,3):
             self.add_snake(position)
            

    def add_snake(self , position):
        snake = Turtle(shape="square")
        snake.color("white")
        snake.penup()
        snake.goto(SNAKE_POSITION[position] , 0)
        self.snakes_number.append(snake)

    def extend(self):
        self.add_snake(self.snakes_number[-1].position())

    def move(self):
        
        for snakes in range(len(self.snakes_number)-1,0,-1):
            new_x =self.snakes_number[snakes-1].xcor()
            new_y = self.snakes_number[snakes-1].ycor()
            self.snakes_number[snakes].goto(new_x , new_y)
        self.snakes_number[0].forward(MOVE_POSITION)

    def up(self):
         
            if self.head.heading()!=DOWN:
                self.head.setheading(90)
      
    def down(self):
            if self.head.heading() !=UP:
                self.head.setheading(270)
  
    def left(self):
        if self.head.heading() != RIGHT:
            self.head.setheading(180)
            

    def right(self):
        if self.head.heading() != LEFT: 
            self.head.setheading(0)