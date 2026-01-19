"""
Particle System for Premium Snake.

This module provides a simple particle system for creating visual effects
like explosions and trails. It's designed to be flexible and reusable.
"""
import pygame
import random
import math

class Particle:
    """
    Represents a single particle in the system.
    """
    def __init__(self, x, y, color, lifetime, velocity=None, size=3):
        self.x = x
        self.y = y
        self.color = color
        self.lifetime = lifetime
        self.initial_lifetime = lifetime
        
        if velocity:
            self.velocity = list(velocity)
        else:
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(50, 150) # pixels per second
            self.velocity = [math.cos(angle) * speed, math.sin(angle) * speed]

        self.size = size
        self.alpha = 255

    def update(self, dt):
        """
        Updates the particle's state.
        
        Args:
            dt: Delta time in seconds.
        """
        self.lifetime -= dt
        
        # Apply velocity
        self.x += self.velocity[0] * dt
        self.y += self.velocity[1] * dt
        
        # Apply damping/friction
        self.velocity[0] *= 0.98
        self.velocity[1] *= 0.98

        # Update alpha for fade-out effect
        if self.lifetime > 0:
            self.alpha = 255 * (self.lifetime / self.initial_lifetime)
        else:
            self.alpha = 0

    def draw(self, surface):
        """Draws the particle on the given surface."""
        if self.is_alive():
            # Create a temporary surface for the particle to handle alpha
            particle_surf = pygame.Surface((self.size * 2, self.size * 2), pygame.SRCALPHA)
            pygame.draw.circle(
                particle_surf, 
                (*self.color, int(self.alpha)), 
                (self.size, self.size), 
                self.size
            )
            # Use additive blending for a glowy effect
            surface.blit(
                particle_surf, 
                particle_surf.get_rect(center=(self.x, self.y)), 
                special_flags=pygame.BLEND_RGB_ADD
            )

    def is_alive(self):
        """Checks if the particle's lifetime has expired."""
        return self.lifetime > 0

class ParticleSystem:
    """
    Manages a collection of particles.
    """
    def __init__(self):
        self.particles = []

    def emit(self, count, x, y, color, lifetime_range):
        """Creates a burst of particles."""
        for _ in range(count):
            lifetime = random.uniform(*lifetime_range)
            self.particles.append(Particle(x, y, color, lifetime))

    def update(self, dt):
        """Updates all particles and removes dead ones."""
        # Update all particles
        for p in self.particles:
            p.update(dt)
        
        # Filter out dead particles
        self.particles = [p for p in self.particles if p.is_alive()]

    def draw(self, surface):
        """Draws all particles."""
        for p in self.particles:
            p.draw(surface)
    
    def is_active(self):
        return len(self.particles) > 0
