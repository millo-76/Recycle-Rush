import random
import pygame

from core.constants import (
    BACKGROUND,
    BLACK,
    BLUE_TEXT,
    BONUS_SCORE,
    DAMAGE_FLASH_DURATION,
    DIFFICULTY_TICK_FRAMES,
    GOLD_TEXT,
    GREEN_TEXT,
    HEIGHT,
    HUD_BORDER,
    HUD_PANEL,
    ITEM_FALL_SPEED,
    ITEM_SPEED_STEP,
    LEVEL_BASE_ITEM_COUNT,
    LEVEL_ITEM_GROWTH_RATE,
    MAX_ITEM_FALL_SPEED,
    MAX_PLAYER_SPEED,
    MIN_SPAWN_INTERVAL_FRAMES,
    MISS_RECYCLE_SCORE,
    ONE_UP_LIFE_AMOUNT,
    PLAYER_SPEED_STEP,
    RECYCLE_SCORE,
    RED_TEXT,
    SCREEN_SHAKE_AMOUNT,
    SCREEN_SHAKE_DURATION,
    SPAWN_INTERVAL_FRAMES,
    SPAWN_INTERVAL_STEP,
    STARTING_LIVES,
    TRASH_LIFE_PENALTY,
    TRASH_SCORE,
    WIDTH,
    COMBO_TIER_2,
    COMBO_TIER_3,
)

from entities.floating_text import FloatingText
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
        self.floating_texts = []
        self.flash_timer = 0
        self.shake_timer = 0
        self.combo = 0
        self.combo_multiplier = 1
        self.level = 1
        self.items_spawned_this_level = 0
        self.items_needed_for_next_level = LEVEL_BASE_ITEM_COUNT
        self.bonus_spawned_this_level = False
        self.one_up_spawned_this_level = False

    def handle_event(self, event: pygame.event.Event) -> None:
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            self.game.change_state("game_over", final_score=self.score, final_level=self.level)

    def handle_input(self) -> None:
        keys = pygame.key.get_pressed()
        self.player.update(keys)

    def get_level(self) -> int:
        return self.level

    def update(self) -> None:
        self.frame_count += 1
        self._spawn_item_if_ready()

        if self._update_items() or self.lives <= 0:
            return

        self._update_floating_texts()
        self._update_effect_timers()

    def _spawn_item_if_ready(self) -> None:
        allow_bonus = not self.bonus_spawned_this_level
        allow_one_up = not self.one_up_spawned_this_level

        new_item = self.spawner.update(
            spawn_interval=self.spawn_interval,
            item_speed=self.item_speed,
            allow_bonus=allow_bonus,
            allow_one_up=allow_one_up,
        )

        if not new_item:
            return

        self.items_spawned_this_level += 1

        if new_item.item_type == "bonus":
            self.bonus_spawned_this_level = True

        if new_item.item_type == "one_up":
            self.one_up_spawned_this_level = True

        self.items.append(new_item)

        if self.items_spawned_this_level >= self.items_needed_for_next_level:
            self.start_next_level()

    def _update_items(self) -> bool:
        for item in self.items[:]:
            item.update()

            if item.rect.colliderect(self.player.hitbox):
                if self._handle_item_collision(item):
                    return True
                continue

            if item.is_off_screen(HEIGHT):
                self._handle_item_miss(item)

        return False

    def _handle_item_collision(self, item) -> bool:
        if item.item_type == "recycle":
            self.on_recycle_catch(item)
        elif item.item_type == "trash":
            self.on_trash_hit(item)
        elif item.item_type == "bonus":
            self.on_bonus_catch(item)
        elif item.item_type == "one_up":
            self.on_one_up_catch(item)

        return self.lives <= 0

    def _handle_item_miss(self, item) -> None:
        if item.item_type == "recycle":
            self.on_recycle_miss(item)
            return

        self.on_trash_miss(item)

    def _update_floating_texts(self) -> None:
        for text in self.floating_texts[:]:
            text.update()
            if text.is_expired():
                self.floating_texts.remove(text)

    def _update_effect_timers(self) -> None:
        if self.flash_timer > 0:
            self.flash_timer -= 1

        if self.shake_timer > 0:
            self.shake_timer -= 1

    def draw(self, screen: pygame.Surface) -> None:
        offset_x = 0
        offset_y = 0
        if self.shake_timer > 0:
            offset_x = random.randint(-SCREEN_SHAKE_AMOUNT, SCREEN_SHAKE_AMOUNT)
            offset_y = random.randint(-SCREEN_SHAKE_AMOUNT, SCREEN_SHAKE_AMOUNT)

        game_surface = pygame.Surface((WIDTH, HEIGHT))
        game_surface.fill(BACKGROUND)

        self.player.draw(game_surface)
        for item in self.items:
            item.draw(game_surface)
        for text in self.floating_texts:
            text.draw(game_surface)

        self._draw_hud(game_surface)

        if self.flash_timer > 0:
            flash = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            flash_alpha = int(110 * (self.flash_timer / DAMAGE_FLASH_DURATION))
            flash.fill((255, 60, 60, flash_alpha))
            game_surface.blit(flash, (0, 0))

        screen.blit(game_surface, (offset_x, offset_y))

    def _draw_hud(self, surface: pygame.Surface) -> None:
        hud_panel = pygame.Rect(10, 10, 220, 170)
        pygame.draw.rect(surface, HUD_PANEL, hud_panel, border_radius=10)
        pygame.draw.rect(surface, HUD_BORDER, hud_panel, width=2, border_radius=10)

        score_text = self.font.render(f"Score: {self.score}", True, BLACK)
        lives_text = self.font.render(f"Lives: {self.lives}", True, BLACK)
        level_text = self.font.render(f"Level: {self.level}", True, BLACK)
        combo_text = self.font.render(f"Combo: x{self.combo_multiplier} ({self.combo})", True, BLACK)

        surface.blit(score_text, (18, 18))
        surface.blit(lives_text, (18, 53))
        surface.blit(level_text, (18, 88))
        surface.blit(combo_text, (18, 123))

    def _update_difficulty(self) -> None:
        if self.frame_count % DIFFICULTY_TICK_FRAMES == 0:
            self.item_speed = min(self.item_speed + ITEM_SPEED_STEP, MAX_ITEM_FALL_SPEED)
            self.spawn_interval = max(
                self.spawn_interval - SPAWN_INTERVAL_STEP,
                MIN_SPAWN_INTERVAL_FRAMES,
            )

    def start_next_level(self) -> None:
        self.level += 1
        self.items_spawned_this_level = 0
        self.bonus_spawned_this_level = False
        self.one_up_spawned_this_level = False

        self.items_needed_for_next_level = int(
            self.items_needed_for_next_level * LEVEL_ITEM_GROWTH_RATE
        )

        self.item_speed = min(
            self.item_speed + ITEM_SPEED_STEP, MAX_ITEM_FALL_SPEED
        )

        self.spawn_interval = max(
            self.spawn_interval - SPAWN_INTERVAL_STEP, MIN_SPAWN_INTERVAL_FRAMES
        )

        self.player.speed = min(
            self.player.speed + PLAYER_SPEED_STEP, MAX_PLAYER_SPEED
        )

    def add_floating_text(
        self,
        text: str,
        position: tuple[int, int],
        color: tuple[int, int, int],
    ) -> None:
        self.floating_texts.append(
            FloatingText(
                text=text,
                position=position,
                color=color,
                font=self.game.fonts["small"],
            )
        )

    def on_recycle_catch(self, item) -> None:
        self.combo += 1
        self.update_combo_multiplier()

        points = RECYCLE_SCORE * self.combo_multiplier
        self.score += points

        self.add_floating_text(f"+{points}", item.rect.center, GREEN_TEXT)
        self.items.remove(item)

    def on_trash_hit(self, item) -> None:
        self.combo = 0
        self.update_combo_multiplier()
        self.score += TRASH_SCORE
        self.lives -= TRASH_LIFE_PENALTY
        self.add_floating_text("-5", item.rect.center, RED_TEXT)
        self.flash_timer = DAMAGE_FLASH_DURATION
        self.shake_timer = SCREEN_SHAKE_DURATION
        self.items.remove(item)

        if self.lives <= 0:
            self.game.change_state("game_over", final_score=self.score, final_level=self.level)

    def on_recycle_miss(self, item) -> None:
        self.score += MISS_RECYCLE_SCORE
        self.add_floating_text("-2", item.rect.center, RED_TEXT)
        self.items.remove(item)

    def on_trash_miss(self, item) -> None:
        self.items.remove(item)

    def on_bonus_catch(self, item) -> None:
        self.score += BONUS_SCORE
        self.add_floating_text("+20", item.rect.center, GOLD_TEXT)
        self.items.remove(item)

    def on_one_up_catch(self, item) -> None:
        self.lives += ONE_UP_LIFE_AMOUNT
        self.add_floating_text("+1 LIFE", item.rect.center, BLUE_TEXT)
        self.items.remove(item)

    def update_combo_multiplier(self) -> None:
        if self.combo >= COMBO_TIER_3:
            self.combo_multiplier = 3
        elif self.combo >= COMBO_TIER_2:
            self.combo_multiplier = 2
        else:
            self.combo_multiplier = 1