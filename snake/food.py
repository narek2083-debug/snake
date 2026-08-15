from turtle import Turtle
import random
class Food:
    def __init__(self):
        self.turtle =Turtle()
        self.turtle.shape('circle')
        self.turtle.penup()
        self.turtle.shapesize(stretch_len= 0.5 , stretch_wid= 0.5)
        self.turtle.color("blue")
        self.turtle.speed('fastest')
        self.refresh()

    def refresh(self):
        random_x = random.randint(-280 , 280)
        random_y = random.randint(-280 , 280)
        self.turtle.goto(random_x , random_y)