from pathlib import Path
import pygame

from core.constants import ITEM_SIZE, PLAYER_HEIGHT, PLAYER_WIDTH


BASE_DIR = Path(__file__).resolve().parent.parent
IMAGE_DIR = BASE_DIR / "assets" / "images"


def load_image(filename: str) -> pygame.Surface:
    return pygame.image.load(IMAGE_DIR / filename).convert_alpha()


def scale_to_fit(image: pygame.Surface, max_size: tuple[int, int]) -> pygame.Surface:
    original_width, original_height = image.get_size()
    max_width, max_height = max_size

    scale = min(max_width / original_width, max_height / original_height)

    new_width = int(original_width * scale)
    new_height = int(original_height * scale)

    return pygame.transform.smoothscale(image, (new_width, new_height))


def load_assets() -> dict[str, pygame.Surface]:
    return {
        "player": scale_to_fit(load_image("player.png"), (PLAYER_WIDTH, PLAYER_HEIGHT)),
        "recycle": scale_to_fit(load_image("recycle.png"), (ITEM_SIZE, ITEM_SIZE)),
        "trash": scale_to_fit(load_image("trash.png"), (ITEM_SIZE, ITEM_SIZE)),
    }