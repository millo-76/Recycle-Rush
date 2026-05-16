import pygame

from core.constants import BLACK, HEIGHT, WHITE, WIDTH

class SplashState:
    def __init__(self, game) -> None:
        self.game = game
        self.font = self.game.fonts["menu"]

    def handle_event(self, event: pygame.event.Event) -> None:
        if event.type == pygame.KEYDOWN or event.type == pygame.MOUSEBUTTONDOWN:
            self.game.change_state("title")

    def handle_input(self) -> None:
        # Splash interactions are handled in events via handle_event.
        return None

    def update(self) -> None:
        # The splash screen is static until input transitions state.
        return None

    def draw(self, screen: pygame.Surface) -> None:
        screen.fill(BLACK)

        image = self.game.assets["welcome_screen"]

        scaled_image = pygame.transform.smoothscale(
            image,
            (650, 650),
        )

        image_rect = scaled_image.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 40))

        screen.blit(scaled_image, image_rect)

        prompt_text = self.font.render(
            "Press any key to continue",
            True,
            WHITE,
        )

        prompt_rect = prompt_text.get_rect(
            center=(WIDTH // 2, HEIGHT - 35)
        )

        screen.blit(prompt_text, prompt_rect)