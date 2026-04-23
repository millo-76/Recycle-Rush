# Recycle Rush 2.0

Recycle Rush 2.0 is a fast-paced arcade game built with Python and Pygame.
Players move a recycling truck left and right to catch recyclable items, avoid trash, and survive as the game speeds up over time.

This project was designed as a clean, modular game architecture exercise with clear state management, reusable systems, and asset-driven entities.

## Gameplay Overview

- Catch recyclable items to gain points.
- Catching trash reduces both score and lives.
- Missing recyclables applies a small score penalty.
- Difficulty increases automatically as item speed rises and spawn intervals shrink.
- The run ends when lives reach zero.

## Controls

- Left Arrow: Move left
- Right Arrow: Move right
- Space (Title Screen): Start game
- R (Game Over): Restart run
- T (Game Over): Return to title screen

## Scoring and Rules

- Recyclable caught: +10
- Trash caught: -5 and lose 1 life
- Recyclable missed: -2
- Starting lives: 3

## Tech Stack

- Python 3
- Pygame

## Project Structure

```text
src/
	main.py               # Entry point
	core/
		game.py             # Main game loop and state switching
		constants.py        # Shared game configuration
		assets.py           # Image loading and scaling
	entities/
		player.py           # Player movement and rendering
		falling_item.py     # Falling item behavior
	states/
		title_screen.py     # Title UI state
		playing.py          # Core gameplay state
		game_over.py        # End screen state
	systems/
		spawner.py          # Item spawn timing and randomization
```

## Run Locally

1. Create and activate a virtual environment (recommended).
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Start the game:

```bash
python src/main.py
```

## Design Notes

- State-driven flow keeps title, gameplay, and game-over behavior isolated.
- Constants centralize tuning values for easier balancing.
- Entity and system separation keeps logic maintainable and extensible.
- Asset scaling ensures consistent visuals regardless of source image size.

## Future Improvements

- Add sound effects and music controls.
- Add persistent high-score tracking.
- Introduce combo multipliers and special item types.
- Expand test coverage for gameplay systems.

## Author

Built by Marja as a portfolio project focused on Python game development fundamentals and clean code structure.
