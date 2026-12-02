import random


WEAPONS = {
    "Club": {"type": "melee", "damage": (1, 6)},
    "Stone": {"type": "ranged", "damage": (1, 4)},
    "Sword": {"type": "melee", "damage": (1, 8)},
}

MONSTERS = {
    "Spider": {"hp": 10, "damage": (1, 3), "speed": 55},
    "Giant Rat": {"hp": 15, "damage": (1, 4), "speed": 75},
    "Bat": {"hp": 5, "damage": (1, 2), "speed": 90},
    "Wild Man": {"hp": 60, "damage": (5, 10), "speed": 65},
}

ARMOUR = {
    "Small Shield": {"points": 10, "protection": 2},
    "Leather Jerkin": {"points": 25, "protection": 6},
}


def roll_damage(low, high, rng=None):
    rng = rng or random
    return rng.randint(low, high)


def apply_armour(hero_hp, armour_points, protection, damage):
    absorbed = min(armour_points, protection, damage)
    remaining_points = armour_points - absorbed
    damage_to_hp = damage - absorbed
    remaining_hp = max(0, hero_hp - damage_to_hp)
    return remaining_hp, remaining_points
