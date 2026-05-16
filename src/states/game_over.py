import pygame

from core.constants import BACKGROUND, BLACK, HEIGHT, WARNING_RED, WIDTH
from core.high_score import save_high_score


class GameOverState:
    def __init__(self, game, final_score: int, final_level: int) -> None:
        self.game = game
        self.final_score = final_score
        self.level_achieved = final_level

        self.title_font = self.game.fonts["title"]
        self.text_font = self.game.fonts["body"]
        self.small_font = self.game.fonts["small"]

        self.is_new_high_score = final_score > self.game.high_score["score"]
        self.initials = ""

    def handle_event(self, event: pygame.event.Event) -> None:
        if event.type != pygame.KEYDOWN:
            return

        if self.is_new_high_score:
            self._handle_high_score_input(event)
            return

        self._handle_post_game_input(event)

    def handle_input(self) -> None:
        # Game-over controls are fully event-driven via handle_event.
        return None

    def update(self) -> None:
        # This screen has no per-frame simulation state to update.
        return None

    def _handle_high_score_input(self, event: pygame.event.Event) -> None:
        if event.key == pygame.K_BACKSPACE:
            self.initials = self.initials[:-1]
        elif len(self.initials) < 3 and event.unicode.isalpha():
            self.initials += event.unicode.upper()

        if len(self.initials) == 3 and event.key == pygame.K_RETURN:
            save_high_score(self.initials, self.final_score)
            self.game.high_score = {
                "initials": self.initials,
                "score": self.final_score,
            }
            self.is_new_high_score = False

    def _handle_post_game_input(self, event: pygame.event.Event) -> None:
        if event.key == pygame.K_r:
            self.game.change_state("playing")
        elif event.key == pygame.K_t:
            self.game.change_state("title")
        elif event.key == pygame.K_ESCAPE:
            self.game.running = False

    def draw(self, screen: pygame.Surface) -> None:
        screen.fill(BACKGROUND)

        logo = self.game.assets["e_logo"]
        logo_rect = logo.get_rect(center=(WIDTH // 2, 115))
        screen.blit(logo, logo_rect)

        panel = pygame.Rect(WIDTH // 2 - 240, 230, 480, 310)
        pygame.draw.rect(screen, (255, 255, 255), panel, border_radius=18)
        pygame.draw.rect(screen, WARNING_RED, panel, width=3, border_radius=18)

        game_over_text = self.title_font.render("Game Over", True, WARNING_RED)
        score_text = self.text_font.render(f"Final Score: {self.final_score}", True, BLACK)
        level_text = self.small_font.render(f"Level Achieved: {self.level_achieved}", True, BLACK)

        screen.blit(game_over_text, game_over_text.get_rect(center=(WIDTH // 2, 280)))
        screen.blit(score_text, score_text.get_rect(center=(WIDTH // 2, 335)))
        screen.blit(level_text, level_text.get_rect(center=(WIDTH // 2, 370)))

        if self.is_new_high_score:
            high_text = self.text_font.render("NEW HIGH SCORE!", True, WARNING_RED)
            enter_text = self.small_font.render("Enter 3 initials:", True, BLACK)
            initials_text = self.title_font.render(self.initials.ljust(3, "_"), True, BLACK)
            save_text = self.small_font.render("Press ENTER to Save", True, BLACK)

            screen.blit(high_text, high_text.get_rect(center=(WIDTH // 2, 405)))
            screen.blit(enter_text, enter_text.get_rect(center=(WIDTH // 2, 440)))
            screen.blit(initials_text, initials_text.get_rect(center=(WIDTH // 2, 480)))

            if len(self.initials) == 3:
                screen.blit(save_text, save_text.get_rect(center=(WIDTH // 2, 520)))

        else:
            high_score = self.game.high_score
            high_text = self.small_font.render(
                f"High Score: {high_score['initials']} {high_score['score']}",
                True,
                BLACK,
            )
            retry_text = self.small_font.render("Press R to Restart", True, BLACK)
            title_text = self.small_font.render("Press T for Title Screen", True, BLACK)
            exit_text = self.small_font.render("Press ESC to Quit", True, BLACK)

            screen.blit(high_text, high_text.get_rect(center=(WIDTH // 2, 405)))
            screen.blit(retry_text, retry_text.get_rect(center=(WIDTH // 2, 440)))
            screen.blit(title_text, title_text.get_rect(center=(WIDTH // 2, 475)))
            screen.blit(exit_text, exit_text.get_rect(center=(WIDTH // 2, 510)))