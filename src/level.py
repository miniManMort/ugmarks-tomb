import pygame


class Level1:
    def __init__(self):
        self.width = 3000
        self.ground_top = 456
        self.ground = [
            pygame.Rect(0, 456, 650, 84),
            pygame.Rect(700, 456, 500, 84),
            pygame.Rect(1240, 456, 520, 84),
            pygame.Rect(1800, 456, 1200, 84),
        ]
        self.hedges = [
            pygame.Rect(520, 360, 130, 96),
            pygame.Rect(1000, 312, 150, 144),
            pygame.Rect(1450, 336, 140, 120),
        ]
        self.trees = [
            pygame.Rect(520, 240, 22, 216),
            pygame.Rect(628, 240, 22, 216),
            pygame.Rect(1000, 192, 22, 264),
            pygame.Rect(1128, 192, 22, 264),
            pygame.Rect(1450, 216, 22, 240),
            pygame.Rect(1568, 216, 22, 240),
        ]
        self.solids = self.ground + self.hedges
        self.entrance = pygame.Rect(2820, 340, 120, 116)

    @property
    def climb_zones(self):
        return [pygame.Rect(rect.left - 10, rect.top, 42, rect.height) for rect in self.trees]
