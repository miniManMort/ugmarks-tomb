import random
import pygame

from src.config import (
    BLACK, HEADER_HEIGHT, SKY, GROUND, TREE, GOLD, WHITE, RED, 
    SCREEN_WIDTH, SCREEN_HEIGHT, FPS, TITLE, HERO_SPEED, JUMP_SPEED,
    CLIMB_SPEED, GRAVITY,
)
from src.combat import WEAPONS, ARMOUR, roll_damage
from src.entities import Hero, Monster, Pickup, Projectile
from src.level import Level1
from src.ui import UI


class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(TITLE)
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 42)
        self.ui = UI(self.font)
        self.reset()

    def reset(self):
        self.level = Level1()
        self.hero = Hero(80, 408)
        self.backpack_open = False
        self.game_over = False
        self.level_complete = False
        self.camera_x = 0
        self.jump_requested = False
        self.melee_requested = False
        self.ranged_requested = False
        self.projectiles = []
        self.pickups = [
            Pickup("Sword", 820, 418),
            Pickup("Small Shield", 1320, 418),
            Pickup("Healing Draft", 1680, 418),
        ]
        self.monsters = [
            Monster("Giant Rat", 430, 420, 40, 36),
            Monster("Spider", 760, 420, 36, 28),
            Monster("Bat", 1170, 260, 36, 26),
            Monster("Giant Rat", 1380, 420, 40, 36),
            Monster("Spider", 1740, 420, 36, 28),
            Monster("Bat", 2100, 240, 36, 26),
            Monster("Wild Man", 2700, 400, 54, 56),
        ]

    def run(self):
        running = True
        while running:
            dt = min(self.clock.tick(FPS) / 1000, 0.034)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r and (self.game_over or self.level_complete):
                        self.reset()
                    elif event.key == pygame.K_b:
                        self.backpack_open = not self.backpack_open
                    elif self.backpack_open and pygame.K_1 <= event.key <= pygame.K_9:
                        self.use_backpack_item(event.key - pygame.K_1)
                    elif event.key == pygame.K_SPACE:
                        self.jump_requested = True
                    elif event.key == pygame.K_a:
                        self.melee_requested = True
                    elif event.key == pygame.K_s:
                        self.ranged_requested = True
            if not self.game_over and not self.level_complete:
                self.update(dt)
            self.draw()
        pygame.quit()

    def use_backpack_item(self, index):
        if index >= len(self.hero.backpack):
            return
        item = self.hero.backpack[index]
        if item == "Healing Draft":
            if self.hero.hp < 100:
                self.hero.hp = min(100, self.hero.hp + 10)
                self.hero.backpack.pop(index)

    def update(self, dt):
        keys = pygame.key.get_pressed()
        if not self.backpack_open:
            self.update_hero(keys, dt)
            self.update_projectiles(dt)
            self.update_monsters(dt)
            self.update_pickups()
        self.camera_x = max(0, min(self.level.width - SCREEN_WIDTH,
                                   self.hero.rect.centerx - SCREEN_WIDTH // 2))
        if self.hero.hp <= 0:
            self.game_over = True

    def update_hero(self, keys, dt):
        h = self.hero
        h.vx = 0
        if keys[pygame.K_LEFT]:
            h.vx = -HERO_SPEED
            h.facing = -1
        if keys[pygame.K_RIGHT]:
            h.vx = HERO_SPEED
            h.facing = 1

        h.climbing = False
        if keys[pygame.K_UP] or keys[pygame.K_DOWN]:
            for zone in self.level.climb_zones:
                if h.rect.inflate(20, 20).colliderect(zone):
                    h.climbing = True
                    h.vy = -CLIMB_SPEED if keys[pygame.K_UP] else CLIMB_SPEED
                    break

        if not h.climbing:
            h.vy += GRAVITY * dt
        h.rect.x += h.vx * dt
        self.resolve_horizontal(h, self.level.solids)
        h.rect.y += h.vy * dt
        h.on_ground = False
        self.resolve_vertical(h, self.level.solids)
        self.clamp_to_ground(h)

        h.rect.left = max(0, h.rect.left)
        h.melee_cooldown = max(0, h.melee_cooldown - dt)
        h.ranged_cooldown = max(0, h.ranged_cooldown - dt)
        h.hit_cooldown = max(0, h.hit_cooldown - dt)

        if self.jump_requested and h.on_ground and not h.climbing:
            h.vy = -JUMP_SPEED
            h.on_ground = False
        self.jump_requested = False

        if self.melee_requested and h.melee_cooldown == 0:
            self.melee_attack()
        self.melee_requested = False
        if self.ranged_requested and h.ranged_cooldown == 0:
            self.ranged_attack()
        self.ranged_requested = False

    def resolve_horizontal(self, entity, solids):
        for solid in solids:
            if entity.rect.colliderect(solid):
                if entity.vx > 0:
                    entity.rect.right = solid.left
                elif entity.vx < 0:
                    entity.rect.left = solid.right

    def resolve_vertical(self, entity, solids):
        for solid in solids:
            if entity.rect.colliderect(solid):
                if entity.vy > 0:
                    entity.rect.bottom = solid.top
                    entity.vy = 0
                    entity.on_ground = True
                elif entity.vy < 0:
                    entity.rect.top = solid.bottom
                    entity.vy = 0

    def clamp_to_ground(self, entity):
        if entity.rect.bottom > self.level.ground_top:
            entity.rect.bottom = self.level.ground_top
            entity.vy = 0
            entity.on_ground = True

    def melee_attack(self):
        h = self.hero
        h.melee_cooldown = 0.38
        damage_range = WEAPONS[h.melee_weapon]["damage"]
        attack_rect = pygame.Rect(h.rect.right if h.facing > 0 else h.rect.left - 54,
                                  h.rect.top + 8, 54, h.rect.height - 8)
        for monster in self.monsters:
            if monster.alive and attack_rect.colliderect(monster.rect):
                monster.take_damage(roll_damage(*damage_range))

    def ranged_attack(self):
        h = self.hero
        if h.stones <= 0:
            return
        h.stones -= 1
        h.ranged_cooldown = 0.28
        x = h.rect.right if h.facing > 0 else h.rect.left - 12
        self.projectiles.append(Projectile(x, h.rect.centery - 6, h.facing))

    def update_projectiles(self, dt):
        for projectile in self.projectiles:
            if not projectile.active:
                continue
            projectile.rect.x += projectile.vx * dt
            for solid in self.level.solids:
                if projectile.rect.colliderect(solid):
                    projectile.active = False
                    break
            for monster in self.monsters:
                if projectile.active and monster.alive and projectile.rect.colliderect(monster.rect):
                    monster.take_damage(roll_damage(1, 4))
                    projectile.active = False
        self.projectiles = [p for p in self.projectiles if p.active
                            and 0 <= p.rect.centerx <= self.level.width]

    def update_monsters(self, dt):
        h = self.hero
        for monster in self.monsters:
            if monster.alive:
                if monster.name == "Wild Man":
                    distance = h.rect.centerx - monster.rect.centerx
                    if abs(distance) < 230:
                        monster.vx = 1 if distance > 0 else -1
                    else:
                        monster.vx = 0
                else:
                    distance = h.rect.centerx - monster.rect.centerx
                    if abs(distance) < 180:
                        monster.vx = 1 if distance > 0 else -1
                monster.attack_cooldown = max(0, monster.attack_cooldown - dt)
                monster.update_ground(dt, self.level.ground, h)
                if monster.name != "Bat":
                    self.clamp_to_ground(monster)
                if monster.rect.colliderect(h.rect):
                    damage = monster.attack()
                    if damage and h.hit_cooldown == 0:
                        h.hit_cooldown = 0.8
                        if h.armour:
                            h.hp, h.armour_points = self.apply_hit(damage)
                            if h.armour_points <= 0:
                                h.armour = None
                                h.armour_points = 0
                        else:
                            h.hp = max(0, h.hp - damage)
        if h.hp <= 0:
            h.take_damage(h.hp)

    def apply_hit(self, damage):
        armour = ARMOUR[self.hero.armour]
        hp, points = __import__("src.combat", fromlist=["apply_armour"]).apply_armour(
            self.hero.hp, self.hero.armour_points, armour["protection"], damage
        )
        return hp, points

    def update_pickups(self):
        h = self.hero
        for pickup in self.pickups:
            if pickup.collected or not h.rect.colliderect(pickup.rect):
                continue
            pickup.collected = True
            if pickup.name in ("Sword", "Small Shield"):
                h.equip(pickup.name)
            elif pickup.name == "Healing Draft" and len(h.backpack) < 9:
                h.backpack.append(pickup.name)

        wild_man = next((m for m in self.monsters if m.name == "Wild Man"), None)
        if (wild_man is None or not wild_man.alive) and h.rect.colliderect(self.level.entrance):
            self.level_complete = True

    def draw(self):
        self.screen.fill(SKY)
        self.draw_world()
        self.ui.draw(self.screen, self.hero, self.backpack_open)
        if self.game_over:
            self.ui.draw_center_message(self.screen, "GAME OVER", "Press R to restart")
        elif self.level_complete:
            self.ui.draw_center_message(self.screen, "LEVEL COMPLETE", "The entrance is open")
        elif self.backpack_open:
            pass
        pygame.display.flip()

    def draw_world(self):
        ground = pygame.Rect(0, 456, self.level.width, 84)
        pygame.draw.rect(self.screen, GROUND,
                         (ground.left - self.camera_x, ground.top, ground.width, ground.height))
        for rect in self.level.hedges:
            pygame.draw.rect(self.screen, TREE,
                             (rect.left - self.camera_x, rect.top, rect.width, rect.height))
        for rect in self.level.trees:
            pygame.draw.rect(self.screen, (90, 66, 38),
                             (rect.left - self.camera_x, rect.top, rect.width, rect.height))
        entrance = pygame.Rect(self.level.entrance.left - self.camera_x,
                               self.level.entrance.top,
                               self.level.entrance.width,
                               self.level.entrance.height)
        pygame.draw.rect(self.screen, GOLD, entrance)
        pygame.draw.rect(self.screen, BLACK, entrance, 5)
        for pickup in self.pickups:
            if not pickup.collected:
                rect = pygame.Rect(pickup.rect.left - self.camera_x, pickup.rect.top,
                                   pickup.rect.width, pickup.rect.height)
                pygame.draw.rect(self.screen, GOLD, rect)
                label = pickup.name[0]
                self.screen.blit(pygame.font.Font(None, 22).render(label, True, BLACK),
                                 (rect.centerx - 5, rect.centery - 8))
        for projectile in self.projectiles:
            rect = projectile.rect.move(-self.camera_x, 0)
            pygame.draw.circle(self.screen, WHITE, rect.center, 6)
        for monster in self.monsters:
            if not monster.alive:
                continue
            color = (120, 70, 40) if monster.name == "Wild Man" else (75, 70, 55)
            if monster.name == "Spider":
                color = (35, 35, 35)
            elif monster.name == "Bat":
                color = (55, 45, 75)
            rect = pygame.Rect(monster.rect.left - self.camera_x, monster.rect.top,
                               monster.rect.width, monster.rect.height)
            pygame.draw.rect(self.screen, color, rect)
            if monster.hp < monster.max_hp:
                pygame.draw.rect(self.screen, RED,
                                 (rect.left, rect.top - 8, rect.width * monster.hp // monster.max_hp, 4))
        h = self.hero
        pygame.draw.rect(self.screen, (50, 90, 170),
                         (h.rect.left - self.camera_x, h.rect.top, h.rect.width, h.rect.height))
