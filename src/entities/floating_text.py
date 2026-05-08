import pygame

from core.constants import FLOATING_TEXT_LIFETIME, FLOATING_TEXT_RISE_SPEED

class FloatingText:
    def __init__(
        self,
        text: str,
        position: tuple[int, int],
        color: tuple[int, int, int],
        font: pygame.font.Font
    ) -> None:
        self.text = text
        self.x, self.y = position
        self.color = color
        self.font = font
        self.lifetime = FLOATING_TEXT_LIFETIME

    def update(self) -> None:
        self.y -= FLOATING_TEXT_RISE_SPEED
        self.lifetime -= 1

    def draw(self, screen: pygame.Surface) -> None:
        surface = self.font.render(self.text, True, self.color)
        rect = surface.get_rect(center=(self.x, self.y))
        screen.blit(surface, rect)

    def is_expired(self) -> bool:
        return self.lifetime <= 0