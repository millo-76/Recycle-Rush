# Recycle Rush

A fast-paced arcade game built with Python and Pygame. Move a recycling truck left and right to catch recyclable items, dodge trash, and survive as the game ramps up in speed and intensity.

## Gameplay

- Catch **recyclable items** to earn points
- Catching **trash** costs you a life and docks points
- **Missing a recyclable** applies a small score penalty
- Every `300` frames item speed increases and spawn intervals shrink
- The run ends when you run out of lives

## Controls

| Key | Action |
|-----|--------|
| `←` / `→` | Move truck |
| `Enter` / `Space` | Start game (title screen) |
| `Esc` | Quit to game over (during play) |
| `R` | Restart (game over screen) |
| `T` | Return to title (game over screen) |
| `Esc` | Quit game (game over screen) |

## Scoring

| Event | Points |
|-------|--------|
| Recyclable caught | +10 |
| Recyclable missed | −2 |
| Trash caught | −5 and −1 life |

Starting lives: **3**

## Tech Stack

- Python 3
- Pygame

## Project Structure

```text
src/
├── main.py                  # Entry point
├── core/
│   ├── game.py              # Main loop and state switching
│   ├── constants.py         # All shared config, sizes, and colors
│   ├── fonts.py             # Centralized font loader
│   ├── assets.py            # Asset registry and scaling helpers
│   ├── asset_loader.py      # Low-level image/sound loading
│   └── config.py            # Environment/path configuration
├── entities/
│   ├── player.py            # Player movement and rendering
│   └── falling_item.py      # Falling item physics and rendering
├── states/
│   ├── splash.py            # Splash / welcome screen
│   ├── title_screen.py      # Title and menu UI
│   ├── playing.py           # Core gameplay state
│   └── game_over.py         # End screen with score display
├── systems/
│   ├── spawner.py           # Item spawn timing and randomization
│   ├── collision.py         # Collision detection helpers
│   ├── scoring.py           # Score calculation logic
│   └── difficulty.py        # Difficulty scaling logic
└── assets/
    ├── images/              # Sprites, backgrounds, branding, screens
    └── sounds/              # Sound effects and music
tests/                       # Test suite (in progress)
```

## Run Locally

```bash
# 1. Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Launch the game
python src/main.py
```

## Architecture Notes

- **State machine** — `Game.change_state()` swaps between `splash`, `title`, `playing`, and `game_over` cleanly with no shared mutable state leaking across screens.
- **Centralized constants** — all tuning values (speeds, sizes, scores, colors) live in `core/constants.py` so balancing requires edits in one place.
- **Shared fonts** — `core/fonts.py` loads all fonts once at startup and exposes them via `game.fonts[...]`; no state creates its own font objects.
- **Entity / system split** — entities own their own rendering and physics; systems handle cross-cutting concerns like spawning, collision, and scoring.

## Author

Built by Marja as a portfolio project focused on Python game architecture and clean, maintainable code.
