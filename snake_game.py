"""
🐍 Snake Game - Advanced Version
"""

import turtle
import random
import time

class SnakeGame:
    def __init__(self):
        # Initial settings
        self.score = 0
        self.high_score = 0
        self.delay = 0.1
        self.level = 1
        
        # Create game window
        self.screen = turtle.Screen()
        self.screen.title("🐍 Snake Game - Python Toolkit Pro")
        self.screen.bgcolor("#1a1a2e")
        self.screen.setup(width=600, height=600)
        self.screen.tracer(0)
        
        # Snake head
        self.head = turtle.Turtle()
        self.head.speed(0)
        self.head.shape("square")
        self.head.color("#00ff88")
        self.head.penup()
        self.head.goto(0, 0)
        self.head.direction = "stop"
        
        # Snake body
        self.body = []
        
        # Food
        self.food = turtle.Turtle()
        self.food.speed(0)
        self.food.shape("circle")
        self.food.color("#ff6b6b")
        self.food.penup()
        self.food.goto(0, 100)
        
        # Score display
        self.score_board = turtle.Turtle()
        self.score_board.speed(0)
        self.score_board.shape("square")
        self.score_board.color("white")
        self.score_board.penup()
        self.score_board.hideturtle()
        self.score_board.goto(0, 260)
        self.update_score()
        
        # Controls
        self.setup_controls()
    
    def setup_controls(self):
        """Set up keyboard controls"""
        self.screen.listen()
        self.screen.onkeypress(self.go_up, "Up")
        self.screen.onkeypress(self.go_down, "Down")
        self.screen.onkeypress(self.go_left, "Left")
        self.screen.onkeypress(self.go_right, "Right")
        self.screen.onkeypress(self.go_up, "w")
        self.screen.onkeypress(self.go_down, "s")
        self.screen.onkeypress(self.go_left, "a")
        self.screen.onkeypress(self.go_right, "d")
    
    def go_up(self):
        if self.head.direction != "down":
            self.head.direction = "up"
    
    def go_down(self):
        if self.head.direction != "up":
            self.head.direction = "down"
    
    def go_left(self):
        if self.head.direction != "right":
            self.head.direction = "left"
    
    def go_right(self):
        if self.head.direction != "left":
            self.head.direction = "right"
    
    def move(self):
        """Move the snake"""
        if self.head.direction == "up":
            y = self.head.ycor()
            self.head.sety(y + 20)
        
        if self.head.direction == "down":
            y = self.head.ycor()
            self.head.sety(y - 20)
        
        if self.head.direction == "left":
            x = self.head.xcor()
            self.head.setx(x - 20)
        
        if self.head.direction == "right":
            x = self.head.xcor()
            self.head.setx(x + 20)
    
    def update_score(self):
        """Update score display"""
        self.score_board.clear()
        text = f"Score: {self.score}  |  High Score: {self.high_score}  |  Level: {self.level}"
        self.score_board.write(text, align="center", font=("Courier", 14, "bold"))
    
    def add_body_segment(self):
        """Add a new segment to the snake body"""
        new_segment = turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape("square")
        new_segment.color("#00cc6a")  # slightly darker green
        new_segment.penup()
        self.body.append(new_segment)
    
    def move_body(self):
        """Move the snake body"""
        # Move body segments from tail to head
        for index in range(len(self.body) - 1, 0, -1):
            x = self.body[index-1].xcor()
            y = self.body[index-1].ycor()
            self.body[index].goto(x, y)
        
        if len(self.body) > 0:
            x = self.head.xcor()
            y = self.head.ycor()
            self.body[0].goto(x, y)
    
    def reset_game(self):
        """Reset the game after collision"""
        time.sleep(1)
        self.head.goto(0, 0)
        self.head.direction = "stop"
        
        # Hide body segments
        for segment in self.body:
            segment.goto(1000, 1000)
        self.body.clear()
        
        # Reset score and speed
        self.score = 0
        self.delay = 0.1
        self.level = 1
        self.update_score()
    
    def check_collisions(self):
        """Check for collisions with walls or body"""
        # Wall collision
        if self.head.xcor() > 280 or self.head.xcor() < -280 or \
           self.head.ycor() > 280 or self.head.ycor() < -280:
            return True
        
        # Body collision
        for segment in self.body:
            if segment.distance(self.head) < 20:
                return True
        
        return False
    
    def place_food(self):
        """Place food at a random position"""
        x = random.randint(-14, 14) * 20
        y = random.randint(-12, 12) * 20
        self.food.goto(x, y)
    
    def run(self):
        """Main game loop"""
        while True:
            self.screen.update()
            
            # Check collision with food
            if self.head.distance(self.food) < 20:
                self.place_food()
                self.add_body_segment()
                
                # Increase score
                self.score += 10 * self.level
                
                # Level up every 50 points (increase speed)
                if self.score % 50 == 0 and self.delay > 0.05:
                    self.level += 1
                    self.delay -= 0.01
                
                # Update high score
                if self.score > self.high_score:
                    self.high_score = self.score
                
                self.update_score()
            
            # Move
            self.move()
            self.move_body()
            
            # Check collisions
            if self.check_collisions():
                self.reset_game()
            
            time.sleep(self.delay)


def play_snake():
    """Function to start the snake game"""
    game = SnakeGame()
    try:
        game.run()
    except turtle.TerminatorException:
        pass


if __name__ == "__main__":
    play_snake()
