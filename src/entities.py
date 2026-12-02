import pygame

from src.config import GRAVITY


class Entity:
    def __init__(self, x, y, width, height, hp):
        self.rect = pygame.Rect(x, y, width, height)
        self.hp = hp
        self.max_hp = hp
        self.alive = True

    def take_damage(self, amount):
        if not self.alive:
            return
        self.hp = max(0, self.hp - amount)
        if self.hp == 0:
            self.alive = False


class Hero(Entity):
    def __init__(self, x, y):
        super().__init__(x, y, 34, 48, 100)
        self.vx = 0
        self.vy = 0
        self.facing = 1
        self.on_ground = False
        self.climbing = False
        self.melee_weapon = "Club"
        self.ranged_weapon = "Stone"
        self.armour = None
        self.armour_points = 0
        self.backpack = []
        self.stones = 12
        self.melee_cooldown = 0
        self.ranged_cooldown = 0
        self.hit_cooldown = 0

    def equip(self, item_name):
        if item_name == "Sword":
            self.melee_weapon = item_name
        elif item_name == "Small Shield":
            self.armour = item_name
            self.armour_points = 10


class Monster(Entity):
    def __init__(self, name, x, y, width=34, height=34):
        from src.combat import MONSTERS
        stats = MONSTERS[name]
        super().__init__(x, y, width, height, stats["hp"])
        self.name = name
        self.damage_range = stats["damage"]
        self.speed = stats["speed"]
        self.vx = 1
        self.vy = 0
        self.attack_cooldown = 0
        self.death_timer = 0

    def update_ground(self, dt, solids, hero):
        if not self.alive:
            self.death_timer += dt
            return
        if self.name == "Bat":
            self.rect.x += self.vx * self.speed * dt
            target_y = max(150, hero.rect.centery - 100)
            self.rect.y += max(-55, min(55, target_y - self.rect.centery)) * dt
        else:
            self.rect.x += self.vx * self.speed * dt
            self.vy += GRAVITY * dt
            self.rect.y += self.vy * dt

            for solid in solids:
                if self.rect.colliderect(solid):
                    if self.vy >= 0:
                        self.rect.bottom = solid.top
                        self.vy = 0

        if self.rect.left < 0:
            self.rect.left = 0
            self.vx = 1
        if any(self.rect.colliderect(solid) for solid in solids):
            self.vx *= -1

    def attack(self, rng=None):
        from src.combat import roll_damage
        if self.attack_cooldown > 0:
            return 0
        damage = roll_damage(*self.damage_range, rng=rng)
        self.attack_cooldown = 0.9
        return damage


class Pickup:
    def __init__(self, name, x, y):
        self.name = name
        self.rect = pygame.Rect(x, y, 28, 28)
        self.collected = False


class Projectile:
    def __init__(self, x, y, facing):
        self.rect = pygame.Rect(x, y, 12, 12)
        self.vx = facing * 470
        self.vy = 0
        self.active = True
