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
    BACKGROUND,
    DAMAGE_FLASH_DURATION,
    SCREEN_SHAKE_DURATION,
    SCREEN_SHAKE_AMOUNT,
    GREEN_TEXT,
    RED_TEXT,
    WIDTH
)
from entities.player import Player
from systems.spawner import Spawner
from entities.floating_text import FloatingText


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
        self.floating_texts = []
        self.flash_timer = 0
        self.shake_timer = 0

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

        for text in self.floating_texts[:]:
            text.update()
            if text.is_expired():
                self.floating_texts.remove(text)
        
        if self.flash_timer > 0:
            self.flash_timer -= 1

        if self.shake_timer > 0:
            self.shake_timer -= 1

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

        for text in self.floating_texts:
            text.draw(screen)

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

        if self.flash_timer > 0:
            flash = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            alpha = int(120 * (self.flash_timer / DAMAGE_FLASH_DURATION))
            flash.fill((255, 0, 0, alpha))
            screen.blit(flash, (0, 0))

        if self.shake_timer > 0:
            shake_x = SCREEN_SHAKE_AMOUNT * (self.shake_timer / SCREEN_SHAKE_DURATION)
            shake_y = SCREEN_SHAKE_AMOUNT * (self.shake_timer / SCREEN_SHAKE_DURATION)
            offset_x = int(shake_x * (-1 if self.frame_count % 2 == 0 else 1))
            offset_y = int(shake_y * (-1 if self.frame_count % 2 == 0 else 1))
            screen.blit(screen, (offset_x, offset_y))

    def on_recycle_catch(self, item) -> None:
        self.score += RECYCLE_SCORE
        self.add_floating_text("+10", item.rect.center, GREEN_TEXT)
        self.items.remove(item)

    def on_trash_hit(self, item) -> None:
        self.score += TRASH_SCORE
        self.lives -= TRASH_LIFE_PENALTY

        self.add_floating_text("-5", item.rect.center, RED_TEXT)
        self.flash_timer = DAMAGE_FLASH_DURATION
        self.shake_timer = SCREEN_SHAKE_DURATION

        self.items.remove(item)

        if self.lives <= 0:
            self.game.change_state("game_over", final_score=self.score)

    def on_recycle_miss(self, item) -> None:
        self.score += MISS_RECYCLE_SCORE
        self.add_floating_text("-2", item.rect.center, RED_TEXT)
        self.items.remove(item)

    def on_trash_miss(self, item) -> None:
        self.items.remove(item)

    def handle_event(self, event: pygame.event.Event) -> None:
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            self.game.change_state("game_over", final_score=self.score)

    def add_floating_text(
        self,
        text: str,
        position: tuple[int, int],
        color: tuple[int, int, int]
    ) -> None:
        self.floating_texts.append(
            FloatingText(
                text=text,
                position=position,
                color=color,
                font=self.game.fonts["small"]
            )
        )