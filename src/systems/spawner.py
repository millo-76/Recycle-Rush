import random

from core.constants import (
    BONUS_ITEM_SPEED_MULTIPLIER,
    ITEM_SIZE,
    WIDTH,
)
from entities.falling_item import FallingItem


class Spawner:
    def __init__(self, assets: dict) -> None:
        self.assets = assets
        self.timer = 0

    def update(
        self,
        spawn_interval: int,
        item_speed: float,
        allow_one_up: bool = False,
        allow_bonus: bool = False,
    ) -> FallingItem | None:
        self.timer += 1

        if self.timer < spawn_interval:
            return None

        self.timer = 0

        item_type = self._choose_item_type(allow_one_up, allow_bonus)

        speed = item_speed
        if item_type == "bonus":
            speed *= BONUS_ITEM_SPEED_MULTIPLIER

        x = random.randint(0, WIDTH - ITEM_SIZE)
        image = self.assets[item_type]

        return FallingItem(
            x=x,
            y=-ITEM_SIZE,
            item_type=item_type,
            image=image,
            speed=speed,
        )

    def _choose_item_type(self, allow_one_up: bool, allow_bonus: bool) -> str:
        if allow_one_up:
            return "one_up"
        
        if allow_bonus:
            return "bonus"

        return random.choices(
            ["recycle", "trash", "bonus"] if allow_bonus else ["recycle", "trash"],
            weights=[55, 35, 10] if allow_bonus else [55, 45],
            k=1,
        )[0]