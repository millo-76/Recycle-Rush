import pygame

from core.constants import (
    BODY_FONT_SIZE,
    MENU_FONT_SIZE,
    SMALL_FONT_SIZE,
    TITLE_FONT_SIZE
)

def load_fonts() -> dict:
    return {
        "title": pygame.font.SysFont(
            "arial",
            TITLE_FONT_SIZE,
            bold=True
        ),
        "menu": pygame.font.SysFont(
            "arial",
            MENU_FONT_SIZE,
            bold=True
        ),
        "body": pygame.font.SysFont(
            "arial",
            BODY_FONT_SIZE
        ),
        "small": pygame.font.SysFont(
            "arial",
            SMALL_FONT_SIZE
        ),
    }