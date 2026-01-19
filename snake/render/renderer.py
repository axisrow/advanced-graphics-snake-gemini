"""
Renderer for the Premium Snake game.

This module is responsible for drawing all game elements onto the screen.
It takes a GameState object and renders it, decoupling the game's logic
from its presentation.
"""
import math
import pygame

from snake.core.game_state import GameState
from snake.render.sprites import create_snake_sprites
from snake import config

def lerp(a, b, t):
    """Linear interpolation from a to b by factor t."""
    return a + (b - a) * t

def lerp_pos(pos1, pos2, t):
    """Linear interpolation for 2D position tuples."""
    return (lerp(pos1[0], pos2[0], t), lerp(pos1[1], pos2[1], t))

class Renderer:
    """
    Handles all drawing operations for the game.
    """
    def __init__(self, surface: pygame.Surface, cell_size: int):
        self.surface = surface
        self.cell_size = cell_size
        self.palette = config.PALETTE
        self.sprites, self.shadow_sprites = create_snake_sprites(cell_size)

    def draw(self, game_state: GameState, interpolation_factor: float):
        """
        Draws the entire game state with interpolation and effects.
        """
        interpolation_factor = max(0.0, min(interpolation_factor, 1.0))
        
        # --- Layer 1: Background ---
        self.surface.fill(self.palette.BACKGROUND)

        # --- Layer 2: Food ---
        if game_state.food_pos:
            self.draw_food(game_state.food_pos)

        # --- Layer 3 & 4: Snake ---
        if not game_state.is_game_over:
            # Layer 3: Snake Shadow
            self._draw_snake_layer(
                snake_body=game_state.snake_body,
                prev_snake_body=game_state.previous_snake_body,
                t=interpolation_factor,
                sprites=self.shadow_sprites,
                offset=config.SNAKE.SHADOW_OFFSET
            )
            # Layer 4: Snake Body
            self._draw_snake_layer(
                snake_body=game_state.snake_body,
                prev_snake_body=game_state.previous_snake_body,
                t=interpolation_factor,
                sprites=self.sprites,
                offset=(0, 0),
                draw_glow=True # Draw glow only for the main body
            )

    def _draw_snake_layer(self, snake_body, prev_snake_body, t, sprites, offset, draw_glow=False):
        """
        Generic method to draw a layer of the snake (body or shadow).
        """
        # --- Head ---
        head_pos = snake_body[0]
        prev_head_pos = prev_snake_body[0]
        
        if len(snake_body) > 1:
            direction = (snake_body[0][0] - snake_body[1][0], snake_body[0][1] - snake_body[1][1])
        else:
            direction = (1, 0)
            
        angle = self._angle_from_direction(direction)
        
        if draw_glow:
            self._draw_head_glow(prev_head_pos, head_pos, t)

        self._blit_interpolated(sprites["head"], angle, prev_head_pos, head_pos, t, offset)

        # --- Tail ---
        if len(snake_body) > 1:
            tail_pos, before_tail_pos = snake_body[-1], snake_body[-2]
            
            if len(prev_snake_body) < len(snake_body):
                prev_tail_pos = tail_pos
            else:
                prev_tail_pos = prev_snake_body[-1]

            direction = (before_tail_pos[0] - tail_pos[0], before_tail_pos[1] - tail_pos[1])
            angle = self._angle_from_direction(direction)
            self._blit_interpolated(sprites["tail"], angle, prev_tail_pos, tail_pos, t, offset)

        # --- Body ---
        for i in range(1, len(snake_body) - 1):
            segment_pos, prev_pos, next_pos = snake_body[i], snake_body[i-1], snake_body[i+1]
            vec_in = (segment_pos[0] - next_pos[0], segment_pos[1] - next_pos[1])
            vec_out = (prev_pos[0] - segment_pos[0], prev_pos[1] - segment_pos[1])
            prev_segment_pos = prev_snake_body[i]

            if vec_in == vec_out: # Straight
                angle = self._angle_from_direction(vec_in)
                self._blit_interpolated(sprites["body_straight"], angle, prev_segment_pos, segment_pos, t, offset)
            else: # Turn
                angle = self._angle_for_turn(vec_in, vec_out)
                self._blit_interpolated(sprites["body_turn"], angle, prev_segment_pos, segment_pos, t, offset)

    def _blit_interpolated(self, sprite, angle, pos1, pos2, t, offset):
        """Rotates and blits a sprite at an interpolated and offset position."""
        interp_grid_pos = lerp_pos(pos1, pos2, t)
        pixel_x = interp_grid_pos[0] * self.cell_size + offset[0]
        pixel_y = interp_grid_pos[1] * self.cell_size + offset[1]

        rotated_sprite = pygame.transform.rotate(sprite, angle)
        rect = rotated_sprite.get_rect(center=(pixel_x + self.cell_size/2, pixel_y + self.cell_size/2))
        self.surface.blit(rotated_sprite, rect)

    def _draw_head_glow(self, pos1, pos2, t):
        """Draws a pulsating glow behind the snake's head."""
        time_sec = pygame.time.get_ticks() / 1000.0
        sin_wave = (math.sin(time_sec * 1.5 * 2 * math.pi) + 1) / 2.0 # Slightly faster pulse
        
        interp_grid_pos = lerp_pos(pos1, pos2, t)
        center_x = (interp_grid_pos[0] + 0.5) * self.cell_size
        center_y = (interp_grid_pos[1] + 0.5) * self.cell_size

        glow_radius = self.cell_size * 0.8 * lerp(0.9, 1.1, sin_wave)
        glow_color = (*config.PALETTE.NEON_CYAN, 100)
        
        glow_surf = pygame.Surface((glow_radius * 2, glow_radius * 2), pygame.SRCALPHA)
        pygame.draw.circle(glow_surf, glow_color, (glow_radius, glow_radius), glow_radius)
        
        # Use a more intense blend mode for a brighter glow
        self.surface.blit(glow_surf, glow_surf.get_rect(center=(center_x, center_y)), special_flags=pygame.BLEND_RGBA_ADD)


    def _angle_from_direction(self, direction):
        """Calculates rotation angle from a direction vector."""
        if direction == (1, 0): return 0
        if direction == (-1, 0): return 180
        if direction == (0, 1): return 270
        if direction == (0, -1): return 90
        return 0
    
    def _angle_for_turn(self, vec_in, vec_out):
        """Calculates the correct angle for a turn segment."""
        if (vec_in, vec_out) in [((1,0), (0,-1)), ((0,1), (-1,0))]: return 0   # Turn from right to up, Turn from down to left
        if (vec_in, vec_out) in [((0,-1), (-1,0)), ((1,0), (0,1))]: return 270 # Turn from up to left, Turn from right to down
        if (vec_in, vec_out) in [((-1,0), (0,1)), ((0,-1), (1,0))]: return 180 # Turn from left to down, Turn from up to right
        if (vec_in, vec_out) in [((0,1), (1,0)), ((-1,0), (0,-1))]: return 90  # Turn from down to right, Turn from left to up
        return 0

    def draw_food(self, food_pos: tuple[int, int]):
        """
        Draws the food with a pulsating and glowing animation.
        """
        # --- Pulsating Scale Animation ---
        time_sec = pygame.time.get_ticks() / 1000.0
        # Sine wave oscillates between -1 and 1. We map it to [0, 1].
        sin_wave = (math.sin(time_sec * config.FOOD.PULSE_HZ * 2 * math.pi) + 1) / 2.0
        # Interpolate scale based on the sine wave
        current_scale = lerp(config.FOOD.PULSE_SCALE_MIN, config.FOOD.PULSE_SCALE_MAX, sin_wave)
        scaled_size = self.cell_size * current_scale
        
        # --- Centering ---
        center_x = (food_pos[0] + 0.5) * self.cell_size
        center_y = (food_pos[1] + 0.5) * self.cell_size

        # --- Glow Effect (Simple) ---
        # A larger, semi-transparent circle drawn behind the food.
        glow_radius = (scaled_size / 2) * (config.FOOD.GLOW_RADIUS / 10) # a bit of arbitrary scaling for visual appeal
        glow_color = (*config.PALETTE.NEON_PINK, 50) # Add alpha component for transparency
        
        # To draw with alpha, we use a temporary surface
        glow_surf = pygame.Surface((glow_radius * 2, glow_radius * 2), pygame.SRCALPHA)
        pygame.draw.circle(glow_surf, glow_color, (glow_radius, glow_radius), glow_radius)
        self.surface.blit(glow_surf, glow_surf.get_rect(center=(center_x, center_y)))

        # --- Food Item ---
        food_rect = pygame.Rect(0, 0, scaled_size, scaled_size)
        food_rect.center = (center_x, center_y)
        pygame.draw.rect(self.surface, config.PALETTE.NEON_PINK, food_rect, border_radius=4)

