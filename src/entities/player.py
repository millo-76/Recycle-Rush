import pygame

from core.constants import (
    HEIGHT,
    PLAYER_HEIGHT,
    PLAYER_HITBOX_SHRINK_X,
    PLAYER_HITBOX_SHRINK_Y,
    PLAYER_SPEED,
    MAX_PLAYER_SPEED,
    PLAYER_SPEED_STEP,
    PLAYER_START_Y_OFFSET,
    PLAYER_WIDTH,
    WIDTH,
)


class Player:
    def __init__(self, image: pygame.Surface) -> None:
        self.image = image

        self.rect = pygame.Rect(
            WIDTH // 2 - PLAYER_WIDTH // 2,
            HEIGHT - PLAYER_START_Y_OFFSET,
            PLAYER_WIDTH,
            PLAYER_HEIGHT,
        )

        self.speed = PLAYER_SPEED

    @property
    def hitbox(self) -> pygame.Rect:
        return self.rect.inflate(
            -PLAYER_HITBOX_SHRINK_X,
            -PLAYER_HITBOX_SHRINK_Y,
        )

    def update(self, keys: pygame.key.ScancodeWrapper) -> None:
        if keys[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.x -= self.speed

        if keys[pygame.K_RIGHT] and self.rect.right < WIDTH:
            self.rect.x += self.speed

    def draw(self, screen: pygame.Surface) -> None:
        image_rect = self.image.get_rect(center=self.rect.center)
        screen.blit(self.image, image_rect)