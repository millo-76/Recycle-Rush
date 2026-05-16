from pathlib import Path
import pygame

from core.constants import (
    BONUS_ITEM_SIZE,
    HEIGHT,
    ITEM_SIZE,
    ONE_UP_ITEM_SIZE,
    PLAYER_HEIGHT,
    PLAYER_WIDTH,
    WIDTH,
)


BASE_DIR = Path(__file__).resolve().parent.parent
IMAGE_DIR = BASE_DIR / "assets" / "images"


def load_image(relative_path: str) -> pygame.Surface:
    path = IMAGE_DIR / relative_path
    return pygame.image.load(path).convert_alpha()


def scale_to_fit(image: pygame.Surface, max_size: tuple[int, int]) -> pygame.Surface:
    original_width, original_height = image.get_size()
    max_width, max_height = max_size

    scale = min(max_width / original_width, max_height / original_height)

    new_width = int(original_width * scale)
    new_height = int(original_height * scale)

    return pygame.transform.smoothscale(image, (new_width, new_height))


def scale_to_fill(image: pygame.Surface, size: tuple[int, int]) -> pygame.Surface:
    return pygame.transform.smoothscale(image, size)


def load_assets() -> dict[str, pygame.Surface]:
    return {
        # Branding
        "full_logo": scale_to_fit(
            load_image("branding/full_logo.png"),
            (420, 260),
        ),
        "e_logo": scale_to_fit(
            load_image("branding/e_logo.PNG"),
            (48, 48),
        ),

        "e_logo_large": scale_to_fit(
            load_image("branding/e_logo.png"),
            (120, 120),
        ),

        # Screens
        "welcome_screen": scale_to_fill(
            load_image("screens/welcome_screen.png"),
            (WIDTH, HEIGHT),
        ),

        # Backgrounds
        "gameplay_background": scale_to_fill(
            load_image("backgrounds/gameplay_background.png"),
            (WIDTH, HEIGHT),
        ),

        # Player
        "player": scale_to_fit(
            load_image("player/truck_player.png"),
            (PLAYER_WIDTH, PLAYER_HEIGHT),
        ),

        # Items
        "recycle": scale_to_fit(
            load_image("items/recycle.png"),
            (ITEM_SIZE, ITEM_SIZE),
        ),
        "trash": scale_to_fit(
            load_image("items/trash.png"),
            (ITEM_SIZE, ITEM_SIZE),
        ),
        "bonus": scale_to_fit(
            load_image("items/bonus.png"),
            (BONUS_ITEM_SIZE, BONUS_ITEM_SIZE),
        ),
        "one_up": scale_to_fit(
            load_image("items/one_up.png"),
            (ONE_UP_ITEM_SIZE, ONE_UP_ITEM_SIZE),
        ),
    }