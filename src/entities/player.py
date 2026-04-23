import pygame

from core.constants import HEIGHT, PLAYER_HEIGHT, PLAYER_SPEED, PLAYER_WIDTH, WIDTH


class Player:
    def __init__(self, image: pygame.Surface) -> None:
        self.rect = pygame.Rect(
            WIDTH // 2 - PLAYER_WIDTH // 2,
            HEIGHT - 60,
            PLAYER_WIDTH,
            PLAYER_HEIGHT,
        )
        self.speed = PLAYER_SPEED
        self.image = image

    def update(self, keys: pygame.key.ScancodeWrapper) -> None:
        if keys[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.x -= self.speed

        if keys[pygame.K_RIGHT] and self.rect.right < WIDTH:
            self.rect.x += self.speed

    def draw(self, screen: pygame.Surface) -> None:
        image_rect = self.image.get_rect(center=self.rect.center)
        screen.blit(self.image, image_rect)
