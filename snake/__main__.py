"""
Main entry point for the Premium Snake game.

This script initializes Pygame and the main GameApp, which runs the scene manager.
"""
import pygame
import sys

from snake import config
from snake.ui.menu import MainMenuScene, GameScene, PauseMenuScene, GameOverScene, SettingsScene
from snake.ui.debug import DebugOverlay
from snake.core import persistence
from snake.audio.sfx import SoundManager

class GameApp:
    """
    The main class for the application. It acts as a scene manager,
    controlling the active scene and handling transitions.
    """
    def __init__(self):
        pygame.init()
        pygame.mixer.init()
        pygame.font.init()

        self.settings = config.GAME_SETTINGS
        self.window_size = (
            self.settings.GRID_SIZE[0] * self.settings.CELL_SIZE,
            self.settings.GRID_SIZE[1] * self.settings.CELL_SIZE
        )

        self.screen = pygame.display.set_mode(self.window_size, vsync=1)
        pygame.display.set_caption("Premium Snake")

        self.clock = pygame.time.Clock()
        self.is_running = True
        self.dt = 0

        self.debug_overlay = DebugOverlay()
        self.highscore = persistence.load_highscore()
        self.sfx = SoundManager()

        # --- Scene Management ---
        # Initialize scenes. Note: PauseMenuScene needs a reference to the GameScene.
        game_scene = GameScene(self)
        self.scenes = {
            "main_menu": MainMenuScene(self),
            "game": game_scene,
            "pause_menu": PauseMenuScene(self, game_scene),
            "game_over": GameOverScene(self),
            "settings": SettingsScene(self)
        }
        self.active_scene = self.scenes["main_menu"]

        # --- Transition Management ---
        self.transition_alpha = 0
        self.transition_target_scene = None
        self.transition_timer = 0
        self.transition_duration = config.UI.TRANSITION_FADE_S
        self.is_transitioning = False

    def run(self):
        """The main game loop."""
        while self.is_running:
            events = pygame.event.get()
            for event in events:
                if event.type == pygame.QUIT:
                    self.is_running = False
                if event.type == pygame.KEYDOWN and event.key == pygame.K_F3:
                    self.debug_overlay.toggle()

            # Handle transition update
            if self.is_transitioning:
                self.transition_timer += self.dt
                half_duration = self.transition_duration / 2.0
                
                if self.transition_timer < half_duration:
                    # Fading out
                    self.transition_alpha = int((self.transition_timer / half_duration) * 255)
                elif self.transition_timer < self.transition_duration:
                    # Fading in
                    if self.transition_target_scene:
                        self._perform_scene_change(self.transition_target_scene)
                        self.transition_target_scene = None
                    self.transition_alpha = int((1.0 - (self.transition_timer - half_duration) / half_duration) * 255)
                else:
                    # Done
                    self.is_transitioning = False
                    self.transition_alpha = 0

            if not self.is_transitioning:
                self.active_scene.handle_events(events)
            
            self.active_scene.update(self.dt)
            self.debug_overlay.update(self.dt)
            
            self.active_scene.draw()
            
            # Draw transition overlay
            if self.transition_alpha > 0:
                fade_surf = pygame.Surface(self.window_size, pygame.SRCALPHA)
                fade_surf.fill((0, 0, 0, self.transition_alpha))
                self.screen.blit(fade_surf, (0, 0))

            self.debug_overlay.draw(self.screen)
            
            pygame.display.flip()
            self.dt = self.clock.tick_busy_loop(self.settings.TARGET_FPS) / 1000.0
        
        self.quit_game()

    def change_scene(self, scene_name):
        """Starts a transition to the active scene."""
        if scene_name in self.scenes and not self.is_transitioning:
            self.transition_target_scene = scene_name
            self.transition_timer = 0
            self.is_transitioning = True
        elif scene_name not in self.scenes:
            print(f"Warning: Scene '{scene_name}' not found.")

    def _perform_scene_change(self, scene_name):
        """Internal method to actually switch the scene object."""
        self.active_scene = self.scenes[scene_name]
        self.active_scene.start_scene()

    def update_window_size(self):
        """Re-initializes the window and scenes after a scale change."""
        self.window_size = (
            self.settings.GRID_SIZE[0] * self.settings.CELL_SIZE,
            self.settings.GRID_SIZE[1] * self.settings.CELL_SIZE
        )
        self.screen = pygame.display.set_mode(self.window_size, vsync=1)
        
        # Recreate scenes that depend on window size
        game_scene = GameScene(self)
        self.scenes["game"] = game_scene
        self.scenes["pause_menu"] = PauseMenuScene(self, game_scene)
        self.scenes["main_menu"] = MainMenuScene(self)
        self.scenes["settings"] = SettingsScene(self)
        self.scenes["game_over"] = GameOverScene(self)
        
        # Keep the active scene consistent
        self.active_scene = self.scenes["settings"]

    # --- Scene-specific callbacks ---
    def go_to_game(self):
        self.change_scene("game")

    def go_to_main_menu(self):
        self.change_scene("main_menu")
        
    def go_to_pause_menu(self):
        self.change_scene("pause_menu")

    def go_to_game_over(self, score):
        if score > self.highscore:
            self.highscore = score
            persistence.save_highscore(self.highscore)
        
        self.scenes["game_over"].set_scores(score, self.highscore)
        self.change_scene("game_over")

    def restart_game(self):
        self.scenes["game"].reset()
        self.change_scene("game")

    def go_to_settings(self):
        self.change_scene("settings")

    def quit_game(self):
        """Clean up and exit the application."""
        self.is_running = False
        pygame.quit()
        sys.exit()

def main():
    """The main function to run the game."""
    app = GameApp()
    app.run()

if __name__ == "__main__":
    main()
