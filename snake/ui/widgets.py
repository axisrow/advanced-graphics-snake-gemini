"""
UI Widgets for Premium Snake.

This module contains reusable UI components, such as buttons.
"""
import pygame
from snake import config

class Button:
    # ... existing Button class ...

class OptionCycle:
    """
    A UI widget that cycles through a list of options.
    """
    def __init__(self, x, y, width, height, label, options, current_index, callback, sfx=None):
        self.rect = pygame.Rect(x, y, width, height)
        self.label = label
        self.options = options
        self.index = current_index
        self.callback = callback
        self.sfx = sfx
        self.font = pygame.font.Font(None, config.UI.SCORE_FONT_SIZE)

        self.is_hovered = False
        self.is_pressed = False

    def handle_event(self, event):
        if event.type == pygame.MOUSEMOTION:
            self.is_hovered = self.rect.collidepoint(event.pos)
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if self.is_hovered and event.button == 1:
                self.is_pressed = True
        elif event.type == pygame.MOUSEBUTTONUP:
            if self.is_pressed and self.is_hovered and event.button == 1:
                if self.sfx:
                    self.sfx.play("click")
                self.index = (self.index + 1) % len(self.options)
                self.callback(self.options[self.index])
            self.is_pressed = False

    def draw(self, surface):
        color = config.PALETTE.ACCENT_PURPLE if self.is_hovered else config.PALETTE.PANEL
        if self.is_pressed: color = config.PALETTE.NEON_PINK
        
        pygame.draw.rect(surface, color, self.rect, border_radius=10)
        
        display_text = f"{self.label}: {self.options[self.index]}"
        text_surf = self.font.render(display_text, True, config.PALETTE.TEXT)
        text_rect = text_surf.get_rect(center=self.rect.center)
        surface.blit(text_surf, text_rect)
