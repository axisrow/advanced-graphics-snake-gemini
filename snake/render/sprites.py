"""
Sprite Management for Premium Snake.

This module is responsible for creating and managing the surfaces used for
drawing game elements. For the initial implementation, it programmatically
generates placeholder graphics for the snake's body parts.
"""
import pygame
from snake import config

def create_snake_sprites(cell_size: int) -> tuple[dict[str, pygame.Surface], dict[str, pygame.Surface]]:
    """
    Generates dictionaries of placeholder sprites for the snake and its shadow.
    """
    sprites = {}
    shadow_sprites = {}
    
    # --- Main Sprites ---
    color = config.PALETTE.NEON_CYAN
    bg_color = config.PALETTE.BACKGROUND
    
    head = pygame.Surface((cell_size, cell_size), pygame.SRCALPHA)
    pygame.draw.rect(head, color, (0, 0, cell_size, cell_size), border_radius=5)
    pygame.draw.polygon(head, bg_color, [(cell_size, 0), (cell_size, cell_size), (cell_size * 0.7, cell_size // 2)])
    sprites["head"] = head

    tail = pygame.Surface((cell_size, cell_size), pygame.SRCALPHA)
    pygame.draw.rect(tail, color, (0, 0, cell_size, cell_size), border_radius=5)
    pygame.draw.polygon(tail, bg_color, [(0,0), (0, cell_size), (cell_size*0.3, cell_size//2)])
    sprites["tail"] = tail

    body_straight = pygame.Surface((cell_size, cell_size), pygame.SRCALPHA)
    pygame.draw.rect(body_straight, color, (0, 0, cell_size, cell_size), border_radius=5)
    sprites["body_straight"] = body_straight

    body_turn = pygame.Surface((cell_size, cell_size), pygame.SRCALPHA)
    pygame.draw.rect(body_turn, color, (0, 0, cell_size, cell_size), border_radius=5)
    cutout = pygame.Rect(0, 0, cell_size // 2, cell_size // 2)
    pygame.draw.rect(body_turn, bg_color, cutout, border_top_left_radius=5)
    sprites["body_turn"] = body_turn

    # --- Shadow Sprites (same shapes, different color) ---
    shadow_color = config.PALETTE.SHADOW
    
    shadow_head = pygame.Surface((cell_size, cell_size), pygame.SRCALPHA)
    pygame.draw.rect(shadow_head, shadow_color, (0, 0, cell_size, cell_size), border_radius=5)
    shadow_sprites["head"] = shadow_head

    shadow_tail = pygame.Surface((cell_size, cell_size), pygame.SRCALPHA)
    pygame.draw.rect(shadow_tail, shadow_color, (0, 0, cell_size, cell_size), border_radius=5)
    shadow_sprites["tail"] = shadow_tail
    
    shadow_straight = pygame.Surface((cell_size, cell_size), pygame.SRCALPHA)
    pygame.draw.rect(shadow_straight, shadow_color, (0, 0, cell_size, cell_size), border_radius=5)
    shadow_sprites["body_straight"] = shadow_straight

    shadow_turn = pygame.Surface((cell_size, cell_size), pygame.SRCALPHA)
    pygame.draw.rect(shadow_turn, shadow_color, (0, 0, cell_size, cell_size), border_radius=5)
    shadow_sprites["body_turn"] = shadow_turn
    
    return sprites, shadow_sprites
