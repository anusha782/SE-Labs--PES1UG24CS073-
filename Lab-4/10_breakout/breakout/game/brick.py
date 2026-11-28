
"""
Brick: supports normal, strong, and unbreakable blocks.
"""

import pygame


class Brick:
    TYPES = {
        "normal": {
            "hits": 1,
            "color": (200, 90, 90)
        },
        "strong": {
            "hits": 3,
            "color": (80, 130, 230)
        },
        "unbreakable": {
            "hits": float("inf"),
            "color": (130, 130, 140)
        }
    }

    def __init__(self, x, y, width, height, brick_type="normal"):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.brick_type = brick_type

        settings = self.TYPES[brick_type]
        self.hits_remaining = settings["hits"]
        self.color = settings["color"]

    def hit(self):
        if self.brick_type == "unbreakable":
            return False

        self.hits_remaining -= 1
        return self.hits_remaining <= 0

    def get_rect(self):
        return pygame.Rect(
            int(self.x), int(self.y),
            self.width, self.height
        )
