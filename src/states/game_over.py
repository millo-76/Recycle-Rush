import pygame

from core.constants import BACKGROUND, BLACK, HEIGHT, WARNING_RED, WIDTH
class GameOverState:
    def __init__(self, game, final_score: int) -> None:
        self.game = game
        self.final_score = final_score
        self.title_font = self.game.fonts["title"]
        self.text_font = self.game.fonts["body"]
        self.small_font = self.game.fonts["small"]

    def handle_event(self, event: pygame.event.Event) -> None:
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                self.game.change_state("playing")
            elif event.key == pygame.K_t:
                self.game.change_state("title")
            elif event.key == pygame.K_ESCAPE:
                self.game.running = False

    def handle_input(self) -> None:
        pass

    def update(self) -> None:
        pass

    def draw(self, screen: pygame.Surface) -> None:
        screen.fill(BACKGROUND)

        logo = self.game.assets["e_logo_large"]
        logo_rect = logo.get_rect(center=(WIDTH // 2, 170))
        screen.blit(logo, logo_rect)

        menu_panel = pygame.Rect(WIDTH // 2 - 220, 300, 440, 250)
        pygame.draw.rect(screen, BACKGROUND, menu_panel, border_radius=18)
        pygame.draw.rect(screen, WARNING_RED, menu_panel, width=3, border_radius=18)

        game_over_text = self.title_font.render("Game Over", True, WARNING_RED)
        score_text = self.text_font.render(f"Final Score: {self.final_score}", True, BLACK)
        retry_text = self.small_font.render("Press R to Restart", True, BLACK)
        title_text = self.small_font.render("Press T for Title Screen", True, BLACK)
        exit_text = self.small_font.render("Press ESC to Quit", True, BLACK)

        game_over_rect = game_over_text.get_rect(center=(WIDTH // 2, 350))
        score_rect = score_text.get_rect(center=(WIDTH // 2, 405))
        retry_rect = retry_text.get_rect(center=(WIDTH // 2, 445))
        title_rect = title_text.get_rect(center=(WIDTH // 2, 480))
        exit_rect = exit_text.get_rect(center=(WIDTH // 2, 515))

        screen.blit(game_over_text, game_over_rect)
        screen.blit(score_text, score_rect)
        screen.blit(retry_text, retry_rect)
        screen.blit(title_text, title_rect)
        screen.blit(exit_text, exit_rect)