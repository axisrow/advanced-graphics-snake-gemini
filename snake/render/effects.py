"""
Visual Effects Management for Premium Snake.

This module contains classes for managing complex, timed visual effects
like the death sequence.
"""
import pygame
import random
from snake import config
from snake.render.particles import ParticleSystem

def lerp(a, b, t):
    """Linear interpolation from a to b by factor t."""
    return a + (b - a) * t

class ScreenShake:
    """
    Manages a screen shake effect.
    """
    def __init__(self):
        self.timer = 0.0
        self.amplitude = 0
        self.duration = 1.0 # default, will be overwritten

    def start(self, duration_ms, amplitude_px):
        """Starts a new screen shake."""
        self.duration = duration_ms / 1000.0
        self.timer = self.duration
        self.amplitude = amplitude_px

    def update(self, dt):
        """Updates the shake timer."""
        if self.is_active:
            self.timer -= dt

    def get_offset(self):
        """
        Gets the current screen offset for the shake.
        Amplitude decreases as the effect runs out.
        """
        if not self.is_active:
            return (0, 0)
        
        # Damping: reduce amplitude as timer runs out
        progress = self.timer / self.duration
        current_amplitude = self.amplitude * progress

        return (
            random.uniform(-current_amplitude, current_amplitude),
            random.uniform(-current_amplitude, current_amplitude)
        )

    @property
    def is_active(self):
        return self.timer > 0


class DeathEffect:
    """
    Orchestrates the multi-stage death effect.
    """
    def __init__(self, particle_system: ParticleSystem, cell_size: int):
        self.particle_system = particle_system
        self.cell_size = cell_size
        self.duration = config.EFFECTS.DEATH_DURATION_S
        self.timer = 0
        self.is_active = False

    def start(self, snake_body):
        """
        Begins the death effect.
        
        Args:
            snake_body: The list of snake segment positions to generate
                        particles from.
        """
        self.timer = self.duration
        self.is_active = True
        
        # Emit particles from each segment of the snake
        for segment in snake_body:
            center_x = (segment[0] + 0.5) * self.cell_size
            center_y = (segment[1] + 0.5) * self.cell_size
            self.particle_system.emit(
                count=5, # Fewer particles per segment for a less chaotic look
                x=center_x,
                y=center_y,
                color=config.PALETTE.NEON_CYAN,
                lifetime_range=(0.3, 0.7)
            )

    def update(self, dt):
        """Updates the effect's timer."""
        if self.is_active:
            self.timer -= dt
            if self.timer <= 0:
                self.is_active = False
                self.timer = 0
    
    def draw(self, surface: pygame.Surface):
        """Draws the effect components (flash and fade)."""
        if not self.is_active:
            return

        progress = 1.0 - (self.timer / self.duration)

        # 1. Flash (first 20% of the effect)
        if progress < 0.2:
            flash_alpha = lerp(200, 0, progress / 0.2)
            flash_surface = pygame.Surface(surface.get_size(), pygame.SRCALPHA)
            flash_surface.fill((*config.PALETTE.WHITE, flash_alpha))
            surface.blit(flash_surface, (0, 0))

        # 2. Fade to black (over the whole duration)
        fade_alpha = lerp(0, 255, progress)
        fade_surface = pygame.Surface(surface.get_size(), pygame.SRCALPHA)
        fade_surface.fill((*config.PALETTE.BACKGROUND, fade_alpha))
        surface.blit(fade_surface, (0, 0))
