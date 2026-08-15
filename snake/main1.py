from turtle import Screen
import snake as snake_
from food import Food
from scoreboard import Scoreboard
import time
screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor('black') 
screen.title('My Snake Game')
screen.tracer(0)
snake=snake_.Snake()
food = Food()
scoreboard= Scoreboard()
screen.listen()
screen.onkey(snake.up, "w")
screen.onkey(snake.down, "s")
screen.onkey(snake.left, "a")
screen.onkey(snake.right, "d")

games_is_on = True
while games_is_on:
    screen.update()
    time.sleep(0.1)
    snake.move()

    if snake.head.distance(food.turtle) < 15:
        food.refresh()
        snake.extend()
        scoreboard.increase_score()

    if snake.head.xcor() > 280 or snake.head.xcor() < -280 or snake.head.ycor() > 280 or snake.head.ycor() < -280:
        games_is_on = False
        scoreboard.game_over()

    for segment in snake.segments:
        if segment == snake.head:
            pass
        elif snake.head.distance(segment) < 10:
            games_is_on = False
            scoreboard.game_over()

screen.exitonclick()