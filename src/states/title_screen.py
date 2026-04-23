import pygame

from core.constants import BLACK, GREEN, HEIGHT, WHITE, WIDTH


class TitleState:
    def __init__(self, game) -> None:
        self.game = game
        self.title_font = pygame.font.SysFont("arial", 52, bold=True)
        self.text_font = pygame.font.SysFont("arial", 28)
        self.small_font = pygame.font.SysFont("arial", 22)

    def handle_event(self, event: pygame.event.Event) -> None:
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                self.game.change_state("playing")

    def handle_input(self) -> None:
        pass

    def update(self) -> None:
        pass

    def draw(self, screen: pygame.Surface) -> None:
        screen.fill(WHITE)

        title_text = self.title_font.render("Recycle Rush 2.0", True, GREEN)
        prompt_text = self.text_font.render("Press SPACE to Start", True, BLACK)
        controls_text = self.small_font.render("Use LEFT and RIGHT arrows to move", True, BLACK)

        title_rect = title_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 80))
        prompt_rect = prompt_text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
        controls_rect = controls_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 50))

        screen.blit(title_text, title_rect)
        screen.blit(prompt_text, prompt_rect)
        screen.blit(controls_text, controls_rect)