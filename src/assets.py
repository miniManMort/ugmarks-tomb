from pathlib import Path

import pygame


ASSET_ROOT = Path(__file__).resolve().parent / "assets"


class Assets:
    def __init__(self):
        self.cache = {}

    def get(self, category, name):
        key = (category, name)
        if key not in self.cache:
            path = ASSET_ROOT / category / f"{name}.png"
            if path.exists():
                image = pygame.image.load(str(path)).convert_alpha()
            else:
                image = pygame.Surface((16, 16), pygame.SRCALPHA)
                image.fill((255, 0, 255))
            self.cache[key] = image
        return self.cache[key]

    def draw(self, surface, category, name, rect, camera_x=0):
        image = self.get(category, name)
        target = pygame.Rect(rect.left - camera_x, rect.top, rect.width, rect.height)
        surface.blit(pygame.transform.scale(image, target.size), target)
