"""
Tests for food spawning logic and core game state.
"""
import pytest
from collections import deque
from snake.core.game_state import GameState

def test_smoke_game_state():
    """
    Smoke test: creating GameState and performing a step without exceptions.
    """
    grid_size = (30, 20)
    game = GameState(grid_size=grid_size)
    assert game.grid_size == grid_size
    assert len(game.snake_body) == 1
    
    # Step simulation
    game.update()
    assert len(game.snake_body) == 1
    assert game.snake_body[0] != (grid_size[0] // 2, grid_size[1] // 2)

def test_food_spawn_not_on_snake():
    """
    Tests that food never spawns on the snake's body.
    We'll fill the snake up to almost the entire board to make it hard to spawn.
    """
    grid_size = (10, 10) # Smaller grid for faster test
    game = GameState(grid_size=grid_size)
    
    # Make the snake cover almost the entire grid except one cell
    all_cells = [(x, y) for x in range(grid_size[0]) for y in range(grid_size[1])]
    game.snake_body = deque(all_cells[:-1])
    target_empty_cell = all_cells[-1]

    # Run the spawn logic many times
    for _ in range(10000):
        game.spawn_food()
        assert game.food_pos not in game.snake_body
        assert game.food_pos == target_empty_cell
