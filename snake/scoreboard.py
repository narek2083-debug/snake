from turtle import Turtle

ALIGNMENT = 'center'
FONT = ('Courier', 24, 'normal' )
class Scoreboard:

    def __init__(self):
        self.score = 0
        self.turtle =Turtle()
        self.turtle.color("white")
        self.turtle.penup()
        self.turtle.goto(0 , 270)
        self.turtle.hideturtle()
        self.update_scoreboard()

    def update_scoreboard(self):
        self.turtle.write(
            f'SCORE: {self.score}',
            align=ALIGNMENT,
            font=FONT
        )

    def game_over(self):
        self.turtle.goto(0 , 0)
        self.turtle.write(
            'GAME OVER',
            align=ALIGNMENT,
            font=FONT
        )

    def increase_score(self):
        self.score+=1
        self.turtle.clear()
        self.update_scoreboard()