import pygame

from core.constants import BACKGROUND, BLACK, HEIGHT, RED, WARNING_RED, WHITE, WIDTH


class GameOverState:
    def __init__(self, game, final_score: int) -> None:
        self.game = game
        self.final_score = final_score
        self.title_font = pygame.font.SysFont("arial", 52, bold=True)
        self.text_font = pygame.font.SysFont("arial", 28)
        self.small_font = pygame.font.SysFont("arial", 22)

    def handle_event(self, event: pygame.event.Event) -> None:
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                self.game.change_state("playing")
            elif event.key == pygame.K_t:
                self.game.change_state("title")

    def handle_input(self) -> None:
        pass

    def update(self) -> None:
        pass

    def draw(self, screen: pygame.Surface) -> None:
        screen.fill(BACKGROUND)

        game_over_text = self.title_font.render("Game Over", True, WARNING_RED)
        score_text = self.text_font.render(f"Final Score: {self.final_score}", True, BLACK)
        retry_text = self.small_font.render("Press R to Restart", True, BLACK)
        title_text = self.small_font.render("Press T for Title Screen", True, BLACK)

        game_over_rect = game_over_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 90))
        score_rect = score_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 20))
        retry_rect = retry_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 40))
        title_rect = title_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 75))

        screen.blit(game_over_text, game_over_rect)
        screen.blit(score_text, score_rect)
        screen.blit(retry_text, retry_rect)
        screen.blit(title_text, title_rect)