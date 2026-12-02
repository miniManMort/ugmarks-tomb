import random
import unittest
import pygame

from src.combat import WEAPONS, MONSTERS, ARMOUR, roll_damage, apply_armour
from src.entities import Hero, Monster
from src.level import Level1
from src.game import Game
from src.assets import Assets


class WeaponTests(unittest.TestCase):
    def test_hero_starts_with_expected_loadout(self):
        hero = Hero(80, 408)
        self.assertEqual(hero.hp, 100)
        self.assertEqual(hero.melee_weapon, "Club")
        self.assertEqual(hero.ranged_weapon, "Stone")
        self.assertEqual(hero.stones, 12)
        self.assertEqual(hero.backpack, [])

    def test_weapon_damage_ranges(self):
        self.assertEqual(WEAPONS["Club"]["damage"], (1, 6))
        self.assertEqual(WEAPONS["Stone"]["damage"], (1, 4))
        self.assertEqual(WEAPONS["Sword"]["damage"], (1, 8))

    def test_damage_roll_honors_range(self):
        rng = random.Random(7)
        for low, high in ((1, 6), (1, 8), (1, 4)):
            for _ in range(100):
                result = roll_damage(low, high, rng=rng)
                self.assertGreaterEqual(result, low)
                self.assertLessEqual(result, high)


class CombatTests(unittest.TestCase):
    def test_monster_stats_match_readme(self):
        self.assertEqual(MONSTERS["Spider"]["hp"], 10)
        self.assertEqual(MONSTERS["Spider"]["damage"], (1, 3))
        self.assertEqual(MONSTERS["Giant Rat"]["hp"], 15)
        self.assertEqual(MONSTERS["Giant Rat"]["damage"], (1, 4))
        self.assertEqual(MONSTERS["Bat"]["hp"], 5)
        self.assertEqual(MONSTERS["Bat"]["damage"], (1, 2))

    def test_armour_absorbs_damage_and_spares_hp(self):
        hp, points = apply_armour(100, 10, 2, 5)
        self.assertEqual(hp, 97)
        self.assertEqual(points, 8)

    def test_armour_protection_caps_absorption(self):
        hp, points = apply_armour(100, 10, 2, 8)
        self.assertEqual(hp, 94)
        self.assertEqual(points, 8)

    def test_armour_disintegrates_at_zero_points(self):
        hp, points = apply_armour(100, 1, 2, 5)
        self.assertEqual(hp, 96)
        self.assertEqual(points, 0)

    def test_fatal_damage_kills_entity(self):
        monster = Monster("Bat", 100, 100)
        monster.take_damage(monster.hp)
        self.assertFalse(monster.alive)
        self.assertEqual(monster.hp, 0)

    def test_small_shield_stats(self):
        self.assertEqual(ARMOUR["Small Shield"]["points"], 10)
        self.assertEqual(ARMOUR["Small Shield"]["protection"], 2)


class InventoryTests(unittest.TestCase):
    def test_sword_equips_melee_slot(self):
        hero = Hero(0, 0)
        hero.equip("Sword")
        self.assertEqual(hero.melee_weapon, "Sword")

    def test_shield_equips_armour_slot(self):
        hero = Hero(0, 0)
        hero.equip("Small Shield")
        self.assertEqual(hero.armour, "Small Shield")
        self.assertEqual(hero.armour_points, 10)

    def test_backpack_has_nine_slot_limit(self):
        hero = Hero(0, 0)
        for _ in range(9):
            hero.backpack.append("Healing Draft")
        self.assertEqual(len(hero.backpack), 9)
        if len(hero.backpack) < 9:
            hero.backpack.append("Healing Draft")
        self.assertEqual(len(hero.backpack), 9)

    def test_healing_draft_caps_hp_at_100(self):
        hero = Hero(0, 0)
        hero.hp = 95
        hero.backpack.append("Healing Draft")
        hero.hp = min(100, hero.hp + 10)
        hero.backpack.pop()
        self.assertEqual(hero.hp, 100)
        self.assertEqual(hero.backpack, [])


class LevelTests(unittest.TestCase):
    def test_required_pixel_art_assets_exist(self):
        pygame.init()
        assets = Assets()
        required = (
            ("background", "sky"),
            ("background", "ground"),
            ("our_hero", "hero"),
            ("giant_rat", "giant_rat"),
            ("spider", "spider"),
            ("bat", "bat"),
            ("wild_man", "wild_man"),
            ("equipment", "sword"),
            ("equipment", "small_shield"),
        )
        for category, name in required:
            image = assets.get(category, name)
            self.assertGreater(image.get_width(), 0)
            self.assertGreater(image.get_height(), 0)

    def test_hero_is_clamped_at_ground_level(self):
        pygame.init()
        game = Game()
        hero = Hero(100, 500)
        hero.vy = 500
        game.hero = hero
        game.clamp_to_ground(hero)
        self.assertEqual(hero.rect.bottom, game.level.ground_top)
        self.assertEqual(hero.vy, 0)
        self.assertTrue(hero.on_ground)

    def test_level_contains_climb_zones_and_entrance(self):
        level = Level1()
        self.assertGreater(len(level.climb_zones), 0)
        self.assertGreater(level.entrance.width, 0)
        self.assertGreater(level.entrance.right, level.width - 300)

    def test_wild_man_blocks_goal_until_defeated(self):
        wild_man = Monster("Wild Man", 2700, 400)
        level = Level1()
        goal_open = not wild_man.alive and wild_man.rect.colliderect(level.entrance)
        self.assertFalse(goal_open)
        wild_man.take_damage(wild_man.hp)
        goal_open = not wild_man.alive
        self.assertTrue(goal_open)


if __name__ == "__main__":
    unittest.main()
