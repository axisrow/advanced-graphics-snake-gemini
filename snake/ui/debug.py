"""
Debug Overlay for Premium Snake.

This module provides an overlay that shows performance metrics like FPS,
frame time, and 1% lows, toggled by the F3 key.
"""
import pygame
import collections
from snake import config

class DebugOverlay:
    """
    Performance overlay triggered by F3.
    Calculates and displays FPS, frame time, and 1% lows.
    """
    def __init__(self):
        self.enabled = False
        self.font = pygame.font.Font(None, config.UI.DEBUG_FONT_SIZE)
        
        # Performance tracking
        self.frame_times = collections.deque(maxlen=120) # Track last 120 frames
        self.update_timer = 0
        self.metrics = {
            "fps": 0,
            "frame_time": 0,
            "one_percent_low": 0
        }

    def toggle(self):
        self.enabled = not self.enabled

    def update(self, dt):
        if not self.enabled:
            return
            
        # dt is in seconds, convert to ms
        ms = dt * 1000.0
        self.frame_times.append(ms)
        
        self.update_timer += dt
        if self.update_timer >= 1.0: # Update metrics once per second
            self.update_timer = 0
            if self.frame_times:
                self.metrics["fps"] = int(1000.0 / (sum(self.frame_times) / len(self.frame_times)))
                self.metrics["frame_time"] = sum(self.frame_times) / len(self.frame_times)
                
                # 1% low calculation
                sorted_times = sorted(self.frame_times)
                one_percent_index = max(1, len(sorted_times) // 100)
                # Take average of the slowest 1% of frames
                slowest_frames = sorted_times[-one_percent_index:]
                self.metrics["one_percent_low"] = sum(slowest_frames) / len(slowest_frames)

    def draw(self, surface):
        if not self.enabled:
            return

        lines = [
            f"FPS: {self.metrics['fps']}",
            f"Frame Time: {self.metrics['frame_time']:.2f} ms",
            f"1% Low: {self.metrics['one_percent_low']:.2f} ms",
            f"Grid: {config.GAME_SETTINGS.GRID_SIZE[0]}x{config.GAME_SETTINGS.GRID_SIZE[1]}"
        ]

        y_offset = 10
        for line in lines:
            text_surf = self.font.render(line, True, config.PALETTE.WHITE)
            # Semi-transparent background for readability
            bg_rect = text_surf.get_rect(topleft=(10, y_offset))
            bg_rect.inflate_ip(4, 4)
            pygame.draw.rect(surface, (0, 0, 0, 150), bg_rect)
            
            surface.blit(text_surf, (10, y_offset))
            y_offset += config.UI.DEBUG_FONT_SIZE + 2
