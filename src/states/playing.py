import pygame

from core.constants import (
    BLACK,
    DIFFICULTY_TICK_FRAMES,
    HEIGHT,
    HUD_BORDER,
    HUD_PANEL,
    ITEM_FALL_SPEED,
    ITEM_SPEED_STEP,
    MAX_ITEM_FALL_SPEED,
    MIN_SPAWN_INTERVAL_FRAMES,
    RECYCLE_SCORE,
    MISS_RECYCLE_SCORE,
    SPAWN_INTERVAL_FRAMES,
    SPAWN_INTERVAL_STEP,
    STARTING_LIVES,
    TRASH_LIFE_PENALTY,
    TRASH_SCORE,
    BACKGROUND
)
from entities.player import Player
from systems.spawner import Spawner


class PlayingState:
    def __init__(self, game) -> None:
        self.game = game
        self.player = Player(self.game.assets["player"])
        self.spawner = Spawner(self.game.assets)
        self.items = []
        self.score = 0
        self.lives = STARTING_LIVES
        self.font = self.game.fonts["body"]

        self.item_speed = ITEM_FALL_SPEED
        self.spawn_interval = SPAWN_INTERVAL_FRAMES
        self.frame_count = 0

    def handle_event(self, event: pygame.event.Event) -> None:
        pass

    def handle_input(self) -> None:
        keys = pygame.key.get_pressed()
        self.player.update(keys)

    def update(self) -> None:
        self.frame_count += 1
        self._update_difficulty()

        new_item = self.spawner.update(
            spawn_interval=self.spawn_interval,
            item_speed=self.item_speed,
        )
        if new_item:
            self.items.append(new_item)

        for item in self.items[:]:
            item.update()

            if item.rect.colliderect(self.player.hitbox):
                if item.item_type == "recycle":
                    self.on_recycle_catch(item)
                else:
                    self.on_trash_hit(item)

                if self.lives <= 0:
                    return

            elif item.is_off_screen(HEIGHT):
                if item.item_type == "recycle":
                    self.on_recycle_miss(item)
                else:
                    self.on_trash_miss(item)

    def _update_difficulty(self) -> None:
        if self.frame_count % DIFFICULTY_TICK_FRAMES == 0:
            self.item_speed = min(
                self.item_speed + ITEM_SPEED_STEP,
                MAX_ITEM_FALL_SPEED,
            )
            self.spawn_interval = max(
                self.spawn_interval - SPAWN_INTERVAL_STEP,
                MIN_SPAWN_INTERVAL_FRAMES,
            )

    def get_level(self) -> int:
        return 1 + (self.frame_count // DIFFICULTY_TICK_FRAMES)

    def draw(self, screen: pygame.Surface) -> None:
        screen.fill(BACKGROUND)
        screen.blit(self.game.assets["gameplay_background"], (0, 0))

        self.player.draw(screen)

        for item in self.items:
            item.draw(screen)

        hud_rect = pygame.Rect(10, 10, 220, 140)
        pygame.draw.rect(screen, HUD_PANEL, hud_rect, border_radius=10)
        pygame.draw.rect(screen, HUD_BORDER, hud_rect, width=2, border_radius=10)

        score_text = self.font.render(f"Score: {self.score}", True, BLACK)
        lives_text = self.font.render(f"Lives: {self.lives}", True, BLACK)
        level_text = self.font.render(f"Level: {self.get_level()}", True, BLACK)
        quit_text = self.font.render("Press ESC to Quit", True, BLACK)

        screen.blit(score_text, (25, 20))
        screen.blit(lives_text, (25, 50))
        screen.blit(level_text, (25, 80))
        screen.blit(quit_text, (25, 110))

    def on_recycle_catch(self, item) -> None:
        self.score += RECYCLE_SCORE
        self.items.remove(item)

    def on_trash_hit(self, item) -> None:
        self.score += TRASH_SCORE
        self.lives -= TRASH_LIFE_PENALTY
        self.items.remove(item)

        if self.lives <= 0:
            self.game.change_state("game_over", final_score=self.score)

    def on_recycle_miss(self, item) -> None:
        self.score += MISS_RECYCLE_SCORE
        self.items.remove(item)

    def on_trash_miss(self, item) -> None:
        self.items.remove(item)

    def handle_event(self, event: pygame.event.Event) -> None:
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            self.game.change_state("game_over", final_score=self.score)