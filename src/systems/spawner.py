import random

from core.constants import ITEM_SIZE, WIDTH
from entities.falling_item import FallingItem


class Spawner:
    def __init__(self, assets: dict) -> None:
        self.assets = assets
        self.timer = 0

    def update(self, spawn_interval: int, item_speed: float) -> FallingItem | None:
        self.timer += 1

        if self.timer >= spawn_interval:
            self.timer = 0
            item_type = random.choice(["recycle", "trash"])
            x = random.randint(0, WIDTH - ITEM_SIZE)
            image = self.assets[item_type]
            return FallingItem(
                x=x,
                y=-ITEM_SIZE,
                item_type=item_type,
                image=image,
                speed=item_speed,
            )

        return None