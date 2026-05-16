import sys
import pygame

from core.assets import load_assets
from core.constants import FPS, HEIGHT, TITLE, WIDTH
from core.fonts import load_fonts
from core.high_score import load_high_score
from states.game_over import GameOverState
from states.playing import PlayingState
from states.title_screen import TitleState
from states.splash import SplashState


class Game:
    def __init__(self) -> None:
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption(TITLE)
        self.clock = pygame.time.Clock()
        self.running = True
        self.assets = load_assets()
        self.fonts = load_fonts()
        pygame.display.set_icon(self.assets["e_logo"])
        self.state = SplashState(self)
        self.high_score = load_high_score()
    def change_state(self, state_name: str, **kwargs) -> None:
        if state_name == "splash":
            self.state = SplashState(self)
        elif state_name == "title":
            self.state = TitleState(self)
        elif state_name == "playing":
            self.state = PlayingState(self)
        elif state_name == "game_over":
            final_score = kwargs.get("final_score", 0)
            final_level = kwargs.get("final_level", 1)
            self.state = GameOverState(self, final_score, final_level)

    def _handle_events(self) -> None:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            else:
                self.state.handle_event(event)

    def run(self) -> None:
        while self.running:
            self._handle_events()
            self.state.handle_input()
            self.state.update()
            self.state.draw(self.screen)

            pygame.display.flip()
            self.clock.tick(FPS)

        pygame.quit()
        sys.exit()