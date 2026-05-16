import pygame

from core.constants import BACKGROUND, BLACK, TITLE_GREEN, WHITE, WIDTH


class TitleState:
    def __init__(self, game) -> None:
        self.game = game
        self.title_font = self.game.fonts["title"]
        self.menu_font = self.game.fonts["menu"]
        self.small_font = self.game.fonts["small"]

    def handle_event(self, event: pygame.event.Event) -> None:
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                self.game.change_state("playing")
            if event.key == pygame.K_RETURN:
                self.game.change_state("playing")
            elif event.key == pygame.K_ESCAPE:
                self.game.running = False

    def handle_input(self) -> None:
        # Title actions are handled in key events via handle_event.
        return None

    def update(self) -> None:
        # The title screen has no frame-based simulation updates.
        return None

    def draw(self, screen: pygame.Surface) -> None:
        screen.fill(BACKGROUND)

        logo = self.game.assets["full_logo"]
        logo_rect = logo.get_rect(center=(WIDTH // 2, 165))
        screen.blit(logo, logo_rect)

        menu_pannel = pygame.Rect(WIDTH // 2 - 180, 330, 360, 210)
        pygame.draw.rect(screen, WHITE, menu_pannel, border_radius=18)
        pygame.draw.rect(screen, TITLE_GREEN, menu_pannel, width=3, border_radius=18)

        start_text = self.menu_font.render("Press ENTER to Start", True, BLACK)
        space_text = self.small_font.render("or Press SPACE to Start", True, BLACK)
        quit_text = self.small_font.render("ESC to Quit", True, BLACK)
        high_score = self.game.high_score
        initials = high_score.get("initials", "---") if isinstance(high_score, dict) else "---"
        score = high_score.get("score", 0) if isinstance(high_score, dict) else 0
        highscore_text = self.small_font.render(f"High Score: {initials} | {score}", True, BLACK)

        start_rect = start_text.get_rect(center=(WIDTH // 2, 375))
        space_rect = space_text.get_rect(center=(WIDTH // 2, 420))
        quit_rect = quit_text.get_rect(center=(WIDTH // 2, 455))
        highscore_rect = highscore_text.get_rect(center=(WIDTH // 2, 500))

        screen.blit(start_text, start_rect)
        screen.blit(space_text, space_rect)
        screen.blit(quit_text, quit_rect)
        screen.blit(highscore_text, highscore_rect)