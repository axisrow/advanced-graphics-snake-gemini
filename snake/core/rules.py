"""
Game Rules and Collision Detection for Premium Snake.

This module contains pure functions that operate on a GameState object
to check for collisions and apply game rules. It is decoupled from the
game loop and has no side effects on the state object itself.
"""

from .game_state import GameState

def check_collisions(game_state: GameState, walls_enabled: bool) -> bool:
    """
    Checks for all collision conditions that would result in a game over.

    Args:
        game_state: The current state of the game.
        walls_enabled: A boolean indicating if wall collisions are active.

    Returns:
        True if a game-ending collision occurred, False otherwise.
    """
    head = game_state.snake_body[0]
    
    # 1. Self-collision
    # Check if the head is in the rest of the body
    body_without_head = list(game_state.snake_body)[1:]
    if head in body_without_head:
        return True

    # 2. Wall collision
    if walls_enabled:
        head_x, head_y = head
        grid_w, grid_h = game_state.grid_size
        if not (0 <= head_x < grid_w and 0 <= head_y < grid_h):
            return True
            
    return False

def check_food_eaten(game_state: GameState) -> bool:
    """
    Checks if the snake's head has reached the food.

    Args:
        game_state: The current state of the game.

    Returns:
        True if the food was eaten, False otherwise.
    """
    if game_state.snake_body[0] == game_state.food_pos:
        return True
    return False
