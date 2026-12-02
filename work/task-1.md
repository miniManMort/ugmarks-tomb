# Task 1 Plan: Implement Level 1 - "Find the Entrance"

## Goal

Create a playable vertical slice for Level 1 using Pygame: a scrolling woodland level where the hero can move and jump, fight woodland monsters, collect the sword and shield, reach the tomb entrance, and defeat the wild man guarding it.

This plan implements the existing README mechanics for Level 1 without adding unrelated systems or later-level content.

## Repository Setup

1. Add a minimal Pygame application structure:
   - `main.py`: application entry point and main loop.
   - `src/config.py`: screen, frame-rate, tile, and balance constants.
   - `src/game.py`: scene/game-state orchestration.
   - `src/entities.py`: shared entity, hero, monster, and item classes.
   - `src/level.py`: Level 1 layout and collision data.
   - `src/combat.py`: damage, armour, death, and weapon resolution.
   - `src/ui.py`: header and status rendering.
   - `assets/`: temporary level art, if the initial implementation needs local image resources.
2. Add `requirements.txt` with Pygame and pin a compatible version.
3. Add pytest or unittest coverage for deterministic logic. Do not require Pygame rendering or a display in unit tests.
4. Keep gameplay assets and tuning values separate from game logic where practical.

## Scope for Level 1

### Environment

- Build a side-scrolling horizontal level containing woodland terrain, ground, gaps, and climbable high hedges/trees.
- Add a visible tomb entrance at the right-hand end of the level.
- Implement camera scrolling while keeping the hero near the centre of the visible play area.
- Prevent the hero and monsters from walking through solid terrain.
- Make hedges and climbable surfaces usable with the up/down keys; document this behavior through the implementation and tests.
- Use collision and spawn coordinates to keep the level reachable without impossible jumps or gaps.

### Hero

- Start with 100 HP.
- Support the following controls:
  - Left/right arrows: horizontal movement.
  - Up/down arrows: climb available surfaces.
  - Space: jump.
  - A: attack with the equipped melee weapon.
  - S: fire the equipped ranged weapon.
  - B: open and use the backpack UI.
- Add four equipment slots: melee weapon, ranged weapon, armour, and backpack.
- Initialize the hero with the Club and a handful of Stone ammunition.
- Implement cooldowns or animation durations for attacks to avoid repeated hits in a single action.
- End the run and display an appropriate game-over state when hero HP reaches zero.

### Equipment and Items

- Add item and equipment definitions matching the README:
  - Club: melee, 1-6 damage.
  - Stone: missile, 1-4 damage.
  - Sword: melee, 1-8 damage.
  - Small Shield: 10 armour points, 2 protection.
  - Healing Draft: restores 10 HP.
- Place the sword and shield in accessible Level 1 locations.
- Implement a backpack with at most nine small-item slots.
- On pickup, place small items in the backpack and equip weapons or armour in the appropriate slot.
- Implement the B-key backpack view, item selection, and healing draft use.
- Define whether a replacement item is equipped or dropped by the hero; for Level 1, unequipped items should remain in the level.

### Combat and Damage

- Add an entity HP system with 0 HP meaning dead.
- Use the README damage ranges for the club, stone, and sword.
- Apply monster damage ranges:
  - Spider: 1-3 damage, 10 HP.
  - Giant Rat: 1-4 damage, 15 HP.
  - Bat: 1-2 damage, 5 HP.
- Resolve armour before hero HP:
  - Absorb damage up to the armour's protection value for one attack.
  - Deduct the remaining damage from hero HP.
  - Remove armour when its armour points reach zero.
- Apply damage once per projectile or melee attack, then use normal combat cooldowns or knockback to prevent unintended repeated hits.
- Remove defeated monsters after a short dissolve effect or directly after their death animation.
- Prevent attacks, movement, and further damage from being processed after a death state.

### Monsters and Guard

- Add Spider, Giant Rat, and Bat enemy classes in Level 1.
- Give each enemy the README speed class and damage/HP values.
- Spawn enemies in woodland sections and gaps/obstacles only where reachable.
- Add the wild man boss at the tomb entrance:
  - Uses a huge club.
  - Is guarded as the final Level 1 encounter.
  - Has a tuned HP value and attack damage suitable for a manageable boss fight.
  - Blocks entry to the tomb until defeated.
- Add a level-complete state after the wild man is defeated and the hero enters the tomb.
- Avoid inventing a post-Level-1 progression screen unless the README scope requires it; show a clear "Level complete" state.

### UI

- Render a header containing:
  - Hero HP.
  - Equipped melee weapon.
  - Equipped ranged weapon.
  - Equipped armour and remaining armour points.
  - Backpack item count/status.
- Render the gameplay area below the header.
- Show in-world pickup prompts or feedback for sword, shield, and healing drafts.
- Show health/HP feedback for the hero and enemies where practical.
- Display game-over and level-complete states.

## Implementation Sequence

1. Create the Pygame window, clock, fixed update loop, and start/load scene.
2. Introduce shared entity classes and basic rectangle/collision helpers.
3. Implement hero movement, jumping, gravity, terrain collision, and climbing.
4. Implement Level 1 terrain, scrolling camera, and tomb/goal geometry.
5. Add damage resolution and stat/item definitions as pure functions/classes.
6. Add melee attacks, stone projectiles, enemy hit detection, and death removal.
7. Add woodland monsters with simple pursuit/patrol behavior.
8. Add sword/shield/healing pickups and equipment/backpack inventory.
9. Add the wild man encounter and goal gating.
10. Add the header, backpack overlay, game-over screen, and level-complete screen.
11. Tune movement, jumps, enemy positions, and combat in a playtest pass.
12. Run automated checks and a manual smoke test.

## Tests

Add focused tests for deterministic behavior:

- Hero starts at 100 HP.
- Hero starts with Club, Stone, and an empty nine-slot backpack.
- Damage falls within each weapon's README range.
- Each monster starts with its documented HP and damage range.
- Armour absorbs up to its max protection; leftover damage reaches HP.
- Armour disintegrates when armour points reach zero.
- Backpack cannot accept more than nine items.
- Healing Draft restores HP by 10 without exceeding 100.
- A fatal monster or hero hit produces the correct dead/game-over state.
- Sword and shield are applied to the correct equipment slots.
- Wild man blocks the entrance until defeated.
- Collisions keep entities above solid terrain and prevent movement through walls.

Keep random damage testable with an injected random generator or RNG seed. Rendering and frame timing should not be asserted in unit tests.

## Verification

1. Install dependencies and launch with `python main.py`.
2. Confirm the window opens and the Level 1 scene starts.
3. Smoke-test left/right movement, jumping, climbing, and camera scrolling.
4. Confirm combat works with melee and stone attacks.
5. Confirm spider, rat, and bat HP/damage behavior.
6. Confirm sword and shield pickup and equipment updates.
7. Confirm backpack capacity and healing draft use.
8. Confirm armour loss and hero HP loss.
9. Confirm the wild man encounter and entrance gate.
10. Confirm hero death and level completion states.
11. Run all automated tests and address failures.

## Completion Criteria

- Level 1 is playable from start to tomb entrance.
- README-defined Level 1 controls and four equipment slots are present.
- Scroll, terrain, climbs, enemies, pickups, boss, UI, and completion/game-over states are implemented.
- No later-level content or unrelated features are required.
- Automated tests cover the core stat, inventory, damage, and state rules listed above.

## Implementation Summary

- Added a complete Pygame entry point and fixed-frame game loop.
- Added Level 1 terrain, gaps, hedges, climb zones, camera scrolling, and a tomb entrance.
- Added the hero loadout, arrow-key movement, jumping, climbing, melee/ranged attacks, and game-over state.
- Added Club, Stone, Sword, Small Shield, and Healing Draft behavior.
- Added Spider, Giant Rat, Bat, and Wild Man encounters with README-based HP and damage ranges.
- Added armour absorption, backpack capacity and use, UI, pickup handling, boss gating, and level completion.
- Added deterministic unittest coverage for core combat, inventory, monster, and level rules.
- Added `requirements.txt` with Pygame 2.6.1.
- Fixed the ground collision issue by clamping the hero and grounded monsters to the Level 1 ground surface after vertical movement.
- Added README-compatible pixel-art assets under `src/assets` with separate folders for backgrounds, monsters, hero, equipment, items, projectiles, terrain, and tomb objects.
