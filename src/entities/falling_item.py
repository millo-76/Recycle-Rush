import pygame

from core.constants import (
    BONUS_ITEM_SIZE,
    ITEM_SIZE,
    ONE_UP_ITEM_SIZE,
)

def get_item_size(item_type: str) -> int:
    if item_type == "bonus":
        return BONUS_ITEM_SIZE
    elif item_type == "one_up":
        return ONE_UP_ITEM_SIZE
    else:
        return ITEM_SIZE

class FallingItem:
    def __init__(
        self,
        x: int,
        y: int,
        item_type: str,
        image: pygame.Surface,
        speed: float,
    ) -> None:
        self.item_type = item_type

        size = get_item_size(item_type)

        self.rect = pygame.Rect(x, y, size, size)
        self.speed = speed
        self.image = image
        self.y_pos = float(y)

    def update(self) -> None:
        self.y_pos += self.speed
        self.rect.y = int(self.y_pos)

    def draw(self, screen: pygame.Surface) -> None:
        image_rect = self.image.get_rect(center=self.rect.center)
        screen.blit(self.image, image_rect)

    def is_off_screen(self, screen_height: int) -> bool:
        return self.rect.y > screen_height
    