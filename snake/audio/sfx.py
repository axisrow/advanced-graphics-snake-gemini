"""
SFX Management for Premium Snake.

This module handles loading and playing sound effects.
It provides a SoundManager class that handles missing assets gracefully.
"""
import pygame
import os
from snake import config

class SoundManager:
    """
    Manages game sound effects.
    """
    def __init__(self):
        self.sounds = {}
        self.enabled = True
        
        # Define paths for the 4 required sounds
        base_path = "snake/assets/sounds"
        sound_files = {
            "eat": "eat.wav",
            "click": "click.wav",
            "death": "death.wav",
            "pause": "pause.wav"
        }

        # Try to load each sound
        for name, filename in sound_files.items():
            path = os.path.join(base_path, filename)
            try:
                if os.path.exists(path):
                    self.sounds[name] = pygame.mixer.Sound(path)
                else:
                    # No sound file found
                    self.sounds[name] = None
            except pygame.error as e:
                print(f"Warning: Could not load sound {filename}: {e}")
                self.sounds[name] = None

    def play(self, name):
        """Plays a sound effect by name."""
        if not self.enabled:
            return
            
        sound = self.sounds.get(name)
        if sound:
            sound.set_volume(config.GAME_SETTINGS.VOLUME)
            sound.play()
        else:
            # Fallback for when files are missing (which they are currently)
            # print(f"DEBUG: Playing sound '{name}' (Asset missing)")
            pass

    def set_volume(self, volume):
        """Sets the volume for all sounds (0.0 to 1.0)."""
        config.GAME_SETTINGS.VOLUME = max(0.0, min(volume, 1.0))
