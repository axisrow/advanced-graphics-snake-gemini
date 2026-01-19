"""
Core Game State Management for Premium Snake.

This module defines the GameState class, which holds and manages the entire
logical state of the game, including the snake, food, score, and game status.
It operates purely on data and has no knowledge of Pygame or rendering.
"""
import random
from collections import deque

class GameState:
    """
    Manages the logical state of the game.
    """
    def __init__(self, grid_size: tuple[int, int] = (30, 20)):
        self.grid_size = grid_size
        self.reset()

    def reset(self):
        """
        Resets the game to its initial state.
        """
        self.snake_body = deque([
            (self.grid_size[0] // 2, self.grid_size[1] // 2)
        ])
        self.previous_snake_body = self.snake_body.copy()
        self.snake_direction = (1, 0) # Start moving right
        self.next_direction = (1, 0)
        
        self.food_pos = None
        self.spawn_food()

        self.score = 0
        self.is_game_over = False
        self.is_paused = False
        
        # A flag to indicate the snake has grown and the tail shouldn't be popped
        self.just_ate = False

    def change_direction(self, new_direction: tuple[int, int]):
        """
        Sets the next direction for the snake, preventing 180-degree turns.
        """
        # Prohibit moving directly opposite
        if (self.snake_direction[0] != -new_direction[0] or 
            self.snake_direction[1] != -new_direction[1]):
            self.next_direction = new_direction

    def update(self):
        """
        Updates the game state by one step. This is the main logic tick.
        """
        if self.is_game_over or self.is_paused:
            return
            
        self.previous_snake_body = self.snake_body.copy()
            
        self.snake_direction = self.next_direction
        head_x, head_y = self.snake_body[0]
        dir_x, dir_y = self.snake_direction
        
        new_head = (head_x + dir_x, head_y + dir_y)
        self.snake_body.appendleft(new_head)
        
        if self.just_ate:
            self.just_ate = False
        else:
            self.snake_body.pop()

    def spawn_food(self):
        """
        Spawns food in a random location not occupied by the snake.
        """
        while True:
            pos = (random.randint(0, self.grid_size[0] - 1),
                   random.randint(0, self.grid_size[1] - 1))
            if pos not in self.snake_body:
                self.food_pos = pos
                return
    
    def grow(self):
        """
        Makes the snake grow by one segment on the next update.
        """
        self.just_ate = True
        self.score += 10
