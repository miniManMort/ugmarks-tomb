import pygame

from src.config import BLACK, HEADER_HEIGHT, RED, WHITE


class UI:
    def __init__(self, font):
        self.font = font
        self.small = pygame.font.Font(None, 24)

    def draw(self, surface, hero, backpack_open):
        pygame.draw.rect(surface, BLACK, (0, 0, surface.get_width(), HEADER_HEIGHT))
        armour = hero.armour or "None"
        lines = [
            f"HP: {hero.hp}/100",
            f"Melee: {hero.melee_weapon}",
            f"Missile: {hero.ranged_weapon} x{hero.stones}",
            f"Armour: {armour}",
        ]
        if hero.armour:
            lines[-1] += f" ({hero.armour_points} AP)"
        for index, line in enumerate(lines):
            surface.blit(self.small.render(line, True, RED if index == 0 and hero.hp < 30 else WHITE),
                         (16 + index * 230, 18))
        surface.blit(self.small.render(f"Backpack: {len(hero.backpack)}/9  [B]", True, WHITE),
                     (16, 52))

        if backpack_open:
            panel = pygame.Rect(surface.get_width() // 2 - 220, 120, 440, 300)
            pygame.draw.rect(surface, BLACK, panel)
            pygame.draw.rect(surface, WHITE, panel, 3)
            title = self.font.render("BACKPACK (1-9 to use)", True, WHITE)
            surface.blit(title, (panel.x + 24, panel.y + 18))
            if not hero.backpack:
                surface.blit(self.small.render("Empty", True, WHITE), (panel.x + 24, panel.y + 70))
            for i, item in enumerate(hero.backpack):
                text = self.small.render(f"{i + 1}. {item}", True, WHITE)
                surface.blit(text, (panel.x + 24, panel.y + 65 + i * 28))

    def draw_center_message(self, surface, title, subtitle=""):
        panel = pygame.Rect(230, 210, 500, 120)
        pygame.draw.rect(surface, BLACK, panel)
        pygame.draw.rect(surface, WHITE, panel, 3)
        surface.blit(self.font.render(title, True, WHITE),
                     (panel.centerx - self.font.size(title)[0] // 2, panel.y + 25))
        if subtitle:
            surface.blit(self.small.render(subtitle, True, WHITE),
                         (panel.centerx - self.small.size(subtitle)[0] // 2, panel.y + 78))
