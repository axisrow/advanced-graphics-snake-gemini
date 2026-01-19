"""
Configuration file for the Premium Snake game.

This file centralizes all the important, tweakable parameters of the game.
All settings are organized into dataclasses for clarity and type safety.
"""

from dataclasses import dataclass
from pygame import Color

# -----------------------------------------------------------------------------
# Color Palette (Strictly from the prompt)
# -----------------------------------------------------------------------------
@dataclass(frozen=True)
class Palette:
    """Neon/Synthwave color palette."""
    BACKGROUND: Color = Color("#070A14")
    PANEL: Color = Color("#0E1630")
    NEON_CYAN: Color = Color("#35F3FF")
    NEON_PINK: Color = Color("#FF3DF2")
    ACCENT_PURPLE: Color = Color("#7B5CFF")
    TEXT: Color = Color("#EAF0FF")
    WHITE: Color = Color("#FFFFFF")
    # Derived colors
    SHADOW: Color = Color(0, 0, 0, 128)

# -----------------------------------------------------------------------------
# Game Settings
# -----------------------------------------------------------------------------
@dataclass
class GameSettings:
    """General game settings."""
    GRID_SIZE: tuple[int, int] = (30, 20)
    TARGET_FPS: int = 120
    MIN_FPS: int = 60
    # User-configurable settings with defaults
    CELL_SIZE: int = 32  # Default scale, can be 16, 20, 24, 28, 32
    MOVE_INTERVAL_MS: int = 110  # Default speed, can be 80, 95, 110, 130, 150
    WALLS_ENABLED: bool = True
    VOLUME: float = 0.5  # 0.0 to 1.0

# -----------------------------------------------------------------------------
# Snake Settings
# -----------------------------------------------------------------------------
@dataclass(frozen=True)
class SnakeSettings:
    """Snake specific visual and behavioral settings."""
    HEAD_COLOR: Color = Palette.NEON_CYAN
    BODY_COLOR: Color = Palette.NEON_CYAN
    TAIL_COLOR: Color = Palette.NEON_CYAN
    GLOW_RADIUS: int = 18
    SHADOW_OFFSET: tuple[int, int] = (3, 3)
    SHADOW_BLUR: int = 8

# -----------------------------------------------------------------------------
# Food Settings
# -----------------------------------------------------------------------------
@dataclass(frozen=True)
class FoodSettings:
    """Food specific visual settings."""
    COLOR: Color = Palette.NEON_PINK
    GLOW_RADIUS: int = 22
    # Idle animation
    PULSE_SCALE_MIN: float = 0.94  # ±6%
    PULSE_SCALE_MAX: float = 1.06
    PULSE_HZ: float = 0.9

# -----------------------------------------------------------------------------
# Effects Settings
# -----------------------------------------------------------------------------
@dataclass(frozen=True)
class EffectsSettings:
    """Settings for visual effects."""
    # Particle burst on eat
    EAT_PARTICLE_COUNT: int = 28
    EAT_PARTICLE_LIFETIME_S: tuple[float, float] = (0.35, 0.75)

    # Screen shake on eat
    SHAKE_AMPLITUDE_PX: int = 3
    SHAKE_DURATION_MS: int = 120

    # Death effect
    DEATH_DURATION_S: float = 0.6

# -----------------------------------------------------------------------------
# UI Settings
# -----------------------------------------------------------------------------
@dataclass(frozen=True)
class UISettings:
    """Settings for UI elements and transitions."""
    TRANSITION_FADE_S: float = 0.25
    FONT_PLACEHOLDER: str = "assets/fonts/placeholder.txt" # Later a real font
    TITLE_FONT_SIZE: int = 72
    MENU_FONT_SIZE: int = 48
    SCORE_FONT_SIZE: int = 36
    DEBUG_FONT_SIZE: int = 18

# -----------------------------------------------------------------------------
# Instantiate settings for global access
# -----------------------------------------------------------------------------
PALETTE = Palette()
GAME_SETTINGS = GameSettings()
SNAKE = SnakeSettings()
FOOD = FoodSettings()
EFFECTS = EffectsSettings()
UI = UISettings()

# --- Derived settings ---
# This is calculated dynamically in the main game class now
# to allow for the 'Scale' setting to be changed.
#
# WINDOW_WIDTH = GAME_SETTINGS.GRID_SIZE[0] * GAME_SETTINGS.CELL_SIZE
# WINDOW_HEIGHT = GAME_SETTINGS.GRID_SIZE[1] * GAME_SETTINGS.CELL_SIZE
# WINDOW_SIZE = (WINDOW_WIDTH, WINDOW_HEIGHT)
