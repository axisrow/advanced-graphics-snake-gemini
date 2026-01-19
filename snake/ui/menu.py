"""
UI Scenes for Premium Snake.

This module defines the different scenes (or screens) of the game,
like the main menu, pause menu, etc. It uses the widgets from widgets.py.
"""
from snake.core.game_state import GameState
from snake.core import rules
from snake.render.renderer import Renderer
from snake.render.particles import ParticleSystem
from snake.render.effects import DeathEffect, ScreenShake

SNAKE_UPDATE = pygame.USEREVENT + 1

class Scene:
    """A base class for all game scenes."""
    def __init__(self, app):
        self.app = app
        self.screen = app.screen

    def start_scene(self):
        """Called when the scene becomes active."""
        pass

    def handle_events(self, events):
        raise NotImplementedError

    def update(self, dt):
        pass

    def draw(self):
        raise NotImplementedError

class MainMenuScene(Scene):
    """The main menu scene."""
    def __init__(self, app):
        super().__init__(app)
        pygame.font.init() # Make sure font module is initialized
        self.title_font = pygame.font.Font(None, config.UI.TITLE_FONT_SIZE)
        
        w, h = self.screen.get_size()
        btn_width, btn_height = 300, 50
        spacing = 20
        
        self.buttons = [
            Button( (w - btn_width) / 2, h / 2, btn_width, btn_height, "Play", self.app.go_to_game, sfx=self.app.sfx),
            Button( (w - btn_width) / 2, h / 2 + (btn_height + spacing), btn_width, btn_height, "Settings", self.app.go_to_settings, sfx=self.app.sfx),
            Button( (w - btn_width) / 2, h / 2 + 2 * (btn_height + spacing), btn_width, btn_height, "Quit", self.app.quit_game, sfx=self.app.sfx),
        ]

    def handle_events(self, events):
        for event in events:
            for button in self.buttons:
                button.handle_event(event)

    def draw(self):
        self.screen.fill(config.PALETTE.BACKGROUND)
        title_surf = self.title_font.render("Premium Snake", True, config.PALETTE.NEON_CYAN)
        title_rect = title_surf.get_rect(center=(self.screen.get_width() / 2, self.screen.get_height() / 4))
        self.screen.blit(title_surf, title_rect)
        for button in self.buttons:
            button.draw(self.screen)


class GameScene(Scene):
    """This scene contains the actual game."""
    def __init__(self, app):
        super().__init__(app)
        self.render_surface = pygame.Surface(self.app.window_size)
        self.game_state = GameState(self.app.settings.GRID_SIZE)
        self.renderer = Renderer(self.render_surface, self.app.settings.CELL_SIZE)
        self.particle_system = ParticleSystem()
        self.death_effect = DeathEffect(self.particle_system, self.app.settings.CELL_SIZE)
        self.screen_shake = ScreenShake()
        self.time_since_last_update = 0.0
        self.death_timer = 0.0

    def start_scene(self):
        self.reset()
        pygame.time.set_timer(SNAKE_UPDATE, self.app.settings.MOVE_INTERVAL_MS)

    def reset(self):
        self.game_state.reset()
        self.particle_system.particles.clear()
        self.death_effect.is_active = False
        self.screen_shake.timer = 0.0
        self.time_since_last_update = 0.0
        self.death_timer = 0.0

    def handle_events(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_p or event.key == pygame.K_SPACE:
                    if not self.game_state.is_game_over:
                        self.app.sfx.play("pause")
                        self.app.go_to_pause_menu()
                
                if not self.death_effect.is_active and not self.game_state.is_game_over:
                    if event.key in (pygame.K_UP, pygame.K_w): self.game_state.change_direction((0, -1))
                    elif event.key in (pygame.K_DOWN, pygame.K_s): self.game_state.change_direction((0, 1))
                    elif event.key in (pygame.K_LEFT, pygame.K_a): self.game_state.change_direction((-1, 0))
                    elif event.key in (pygame.K_RIGHT, pygame.K_d): self.game_state.change_direction((1, 0))

                if event.key == pygame.K_r: self.reset()
            
            if event.type == SNAKE_UPDATE and not self.death_effect.is_active:
                self.update_game_logic()
    
    def update_game_logic(self):
        self.time_since_last_update = 0.0
        if self.game_state.is_game_over: return

        eaten_pos = self.game_state.snake_body[0]
        self.game_state.update()

        if rules.check_food_eaten(self.game_state):
            self.game_state.grow()
            self.trigger_eat_effects(eaten_pos)
            self.game_state.spawn_food()

        if not self.game_state.is_game_over and rules.check_collisions(self.game_state, self.app.settings.WALLS_ENABLED):
            self.game_state.is_game_over = True
            self.app.sfx.play("death")
            self.death_effect.start(self.game_state.snake_body)
            self.death_timer = pygame.time.get_ticks()

    def trigger_eat_effects(self, grid_pos):
        self.app.sfx.play("eat")
        self.screen_shake.start(config.EFFECTS.SHAKE_DURATION_MS, config.EFFECTS.SHAKE_AMPLITUDE_PX)
        center_x = (grid_pos[0] + 0.5) * self.app.settings.CELL_SIZE
        center_y = (grid_pos[1] + 0.5) * self.app.settings.CELL_SIZE
        self.particle_system.emit(config.EFFECTS.EAT_PARTICLE_COUNT, center_x, center_y, config.PALETTE.NEON_PINK, config.EFFECTS.EAT_PARTICLE_LIFETIME_S)

    def update(self, dt):
        # Only update game elements if not paused
        if self.app.active_scene == self:
            self.screen_shake.update(dt)
            self.death_effect.update(dt)
            self.particle_system.update(dt)
            if not self.death_effect.is_active:
                self.time_since_last_update += dt

            # After death effect, go to game over screen
            if self.game_state.is_game_over and not self.death_effect.is_active and self.death_timer > 0:
                self.app.go_to_game_over(self.game_state.score)
                self.death_timer = 0 # Prevent re-triggering

    def draw(self):
        interpolation_factor = self.time_since_last_update / (self.app.settings.MOVE_INTERVAL_MS / 1000.0)
        self.renderer.draw(self.game_state, interpolation_factor)
        self.particle_system.draw(self.render_surface)
        self.death_effect.draw(self.render_surface)
        
        self.screen.fill(config.PALETTE.BACKGROUND)
        shake_offset = self.screen_shake.get_offset()
        self.screen.blit(self.render_surface, shake_offset)


class PauseMenuScene(Scene):
    """A pause menu that overlays the game screen."""
    def __init__(self, app, game_scene):
        super().__init__(app)
        self.game_scene = game_scene # To draw it as a background
        self.overlay = pygame.Surface(app.window_size, pygame.SRCALPHA)
        self.overlay.fill((0, 0, 0, 180))
        self.title_font = pygame.font.Font(None, config.UI.TITLE_FONT_SIZE)

        w, h = self.screen.get_size()
        btn_width, btn_height = 300, 50
        spacing = 20
        
        self.buttons = [
            Button( (w - btn_width) / 2, h / 2 - 50, btn_width, btn_height, "Resume", self.app.go_to_game, sfx=self.app.sfx),
            Button( (w - btn_width) / 2, h / 2 + (btn_height + spacing) - 50, btn_width, btn_height, "Restart", self.app.restart_game, sfx=self.app.sfx),
            Button( (w - btn_width) / 2, h / 2 + 2*(btn_height + spacing) - 50, btn_width, btn_height, "Settings", self.app.go_to_settings, sfx=self.app.sfx),
            Button( (w - btn_width) / 2, h / 2 + 3*(btn_height + spacing) - 50, btn_width, btn_height, "Quit to Menu", self.app.go_to_main_menu, sfx=self.app.sfx),
        ]

    def handle_events(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN and event.key in (pygame.K_p, pygame.K_SPACE, pygame.K_ESCAPE):
                self.app.go_to_game() # Unpause
            for button in self.buttons:
                button.handle_event(event)

    def draw(self):
        self.game_scene.draw() # Draw the frozen game
        self.screen.blit(self.overlay, (0,0)) # Draw the dark overlay
        title_surf = self.title_font.render("Paused", True, config.PALETTE.TEXT)
        title_rect = title_surf.get_rect(center=(self.screen.get_width() / 2, self.screen.get_height() / 4))
        self.screen.blit(title_surf, title_rect)
        for button in self.buttons:
            button.draw(self.screen)


class GameOverScene(Scene):
    """A screen that shows the player's score after dying."""
    def __init__(self, app):
        super().__init__(app)
        self.score = 0
        self.highscore = 0 # Will be loaded
        self.title_font = pygame.font.Font(None, config.UI.TITLE_FONT_SIZE)
        self.score_font = pygame.font.Font(None, config.UI.MENU_FONT_SIZE)

        w, h = self.screen.get_size()
        btn_width, btn_height = 300, 50
        spacing = 20

        self.buttons = [
            Button( (w - btn_width) / 2, h / 2 + 50, btn_width, btn_height, "Restart", self.app.restart_game, sfx=self.app.sfx),
            Button( (w - btn_width) / 2, h / 2 + btn_height + spacing + 50, btn_width, btn_height, "Quit to Menu", self.app.go_to_main_menu, sfx=self.app.sfx),
        ]

    def start_scene(self):
        # In a real implementation, we'd load the highscore from a file
        pass 

    def set_scores(self, score, highscore):
        self.score = score
        self.highscore = highscore

    def handle_events(self, events):
        for event in events:
            for button in self.buttons:
                button.handle_event(event)
    
    def draw(self):
        self.screen.fill(config.PALETTE.BACKGROUND)
        
        # Title
        title_surf = self.title_font.render("Game Over", True, config.PALETTE.NEON_PINK)
        title_rect = title_surf.get_rect(center=(self.screen.get_width() / 2, self.screen.get_height() / 4))
        self.screen.blit(title_surf, title_rect)

        # Scores
        score_text = f"Score: {self.score}"
        h_score_text = f"Highscore: {self.highscore}"
        score_surf = self.score_font.render(score_text, True, config.PALETTE.TEXT)
        h_score_surf = self.score_font.render(h_score_text, True, config.PALETTE.TEXT)
        score_rect = score_surf.get_rect(center=(self.screen.get_width() / 2, self.screen.get_height()/2 - 40))
        h_score_rect = h_score_surf.get_rect(center=(self.screen.get_width() / 2, self.screen.get_height()/2))
        self.screen.blit(score_surf, score_rect)
        self.screen.blit(h_score_surf, h_score_rect)

        # Buttons
        for button in self.buttons:
            button.draw(self.screen)


class SettingsScene(Scene):
    """Functional settings screen."""
    def __init__(self, app):
        super().__init__(app)
        self.title_font = pygame.font.Font(None, config.UI.TITLE_FONT_SIZE)
        
        w, h = self.screen.get_size()
        btn_width, btn_height = 400, 50
        spacing = 15

        # Define options as per strict requirements
        scales = [16, 20, 24, 28, 32]
        speeds = [80, 95, 110, 130, 150]
        walls = [True, False]
        volumes = [0, 25, 50, 75, 100]

        from snake.ui.widgets import OptionCycle
        self.widgets = [
            OptionCycle((w-btn_width)/2, 120, btn_width, btn_height, "Scale (Cell Size)", scales, scales.index(config.GAME_SETTINGS.CELL_SIZE), self.set_scale, sfx=self.app.sfx),
            OptionCycle((w-btn_width)/2, 120 + (btn_height+spacing), btn_width, btn_height, "Speed (Interval ms)", speeds, speeds.index(config.GAME_SETTINGS.MOVE_INTERVAL_MS), self.set_speed, sfx=self.app.sfx),
            OptionCycle((w-btn_width)/2, 120 + 2*(btn_height+spacing), btn_width, btn_height, "Walls", walls, walls.index(config.GAME_SETTINGS.WALLS_ENABLED), self.set_walls, sfx=self.app.sfx),
            OptionCycle((w-btn_width)/2, 120 + 3*(btn_height+spacing), btn_width, btn_height, "Volume", volumes, volumes.index(int(config.GAME_SETTINGS.VOLUME * 100)), self.set_volume, sfx=self.app.sfx),
            Button((w-btn_width)/2, 120 + 4*(btn_height+spacing) + 20, btn_width, btn_height, "Back to Menu", self.app.go_to_main_menu, sfx=self.app.sfx)
        ]

    def set_scale(self, value):
        config.GAME_SETTINGS.CELL_SIZE = value
        self.app.update_window_size()

    def set_speed(self, value):
        config.GAME_SETTINGS.MOVE_INTERVAL_MS = value

    def set_walls(self, value):
        config.GAME_SETTINGS.WALLS_ENABLED = value

    def set_volume(self, value):
        config.GAME_SETTINGS.VOLUME = value / 100.0

    def handle_events(self, events):
        for event in events:
            for widget in self.widgets:
                widget.handle_event(event)

    def draw(self):
        self.screen.fill(config.PALETTE.BACKGROUND)
        title_surf = self.title_font.render("Settings", True, config.PALETTE.NEON_CYAN)
        title_rect = title_surf.get_rect(center=(self.screen.get_width()/2, 70))
        self.screen.blit(title_surf, title_rect)
        for widget in self.widgets:
            widget.draw(self.screen)
