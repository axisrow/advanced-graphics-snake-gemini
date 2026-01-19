# Premium Snake (Neon/Synthwave Edition)

A premium, highly-polished Snake game built with Python and Pygame-CE. Featuring smooth animations, advanced visual effects, and a complete UI system.

![Snake Header Placeholder](https://via.placeholder.com/800x400.png?text=Premium+Snake+Neon+Edition)

## Features

- **Smooth Interpolated Movement**: Logical grid-based movement with continuous visual interpolation for 120 FPS fluid motion.
- **Premium Graphics**:
  - **Articulated Snake Body**: Proper segments for head, tail, straight sections, and smooth turns.
  - **Dynamic Shadows**: Soft, layered shadows for the snake body.
  - **Neon Glow**: Pulsating glow effects for the snake's head and food items.
  - **Particle System**: Disintegration effect upon death and bursts when eating food.
  - **Screen Shake**: High-impact feedback when collecting items.
  - **Death Sequence**: 0.6s multi-stage effect including flash, particles, and fade.
- **Complete UI/UX**:
  - **Main Menu**: Play, Settings, and Quit.
  - **Pause Menu**: Resume, Restart, Settings, and Quit to Menu.
  - **Game Over Screen**: Shows current score and persistent high score.
  - **Smooth Transitions**: 250ms fade-in/fade-out between all screens.
- **Performance Monitoring**: Real-time FPS, frame time, and 1% low metrics (Toggle with **F3**).
- **Persistence**: High scores are automatically saved to `save/highscore.json`.

## Technology Stack

- **Language**: Python 3.11+
- **Library**: [Pygame-CE](https://pygame-ce.org/) (Community Edition)
- **Architecture**: Decoupled Core (Logic) and Render (Visuals) layers.

## Installation

1.  **Clone the repository**:
    ```bash
    git clone <repository-url>
    cd premium-snake
    ```

2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## Running the Game

Run the game using the module execution command:
```bash
python -m snake
```

## Controls

| Key | Action |
| :--- | :--- |
| **Arrow Keys / WASD** | Move the Snake |
| **P / Space** | Pause / Resume Game |
| **R** | Restart Game |
| **Esc / Q** | Quit / Back to Menu |
| **F3** | Toggle Debug Overlay |

## Visual Style (Neon/Synthwave)

The game utilizes a strict neon palette:
- **Background**: `#070A14`
- **Panels**: `#0E1630`
- **Neon Cyan**: `#35F3FF` (Snake)
- **Neon Pink**: `#FF3DF2` (Food / Accents)
- **Accent Purple**: `#7B5CFF` (Buttons)
- **Text**: `#EAF0FF`

---

*Developed as a premium coding agent showcase.*