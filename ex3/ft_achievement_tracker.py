#!/usr/bin/env python3


import random


ACHIEVEMENTS = [
    'Crafting Genius',
    'World Savior',
    'Master Explorer',
    'Collector Supreme',
    'Untouchable',
    'Boss Slayer',
    'Strategist',
    'Unstoppable',
    'Speed Runner',
    'Survivor',
    'Treasure Hunter',
    'First Steps',
    'Sharp Mind',
    'Hidden Path Finder',
    'Night Owl',
    'Perfectionist',
    'Lucky Strike',
    'Silent Shadow',
    'Dragon Tamer',
    'Legend Reborn',
]


def gen_player_achievements(achievements: list[str]) -> set[str]:
    count = random.randint(2, len(achievements) - 1)
    return set(random.sample(achievements, count))


def main() -> None:
    print("=== Achievement Tracker System ===\n")

    achievements_set = set(ACHIEVEMENTS)

    alice = gen_player_achievements(ACHIEVEMENTS)
    bob = gen_player_achievements(ACHIEVEMENTS)
    charlie = gen_player_achievements(ACHIEVEMENTS)
    dylan = gen_player_achievements(ACHIEVEMENTS)

    print(f"Player Alice: {alice}")
    print(f"Player Bob: {bob}")
    print(f"Player Charlie: {charlie}")
    print(f"Player Dylan: {dylan}\n")

    print(f"All distinct achievements: {alice.union(bob, charlie, dylan)}")

    print(f"Common achievements: {alice.intersection(bob, charlie, dylan)}\n")

    print(f"Only Alice has: {alice.difference(bob, charlie, dylan)}")
    print(f"Only Bob has: {bob.difference(alice, charlie, dylan)}")
    print(f"Only Charlie has: {charlie.difference(alice, bob, dylan)}")
    print(f"Only Dylan has: {dylan.difference(alice, bob, charlie)}\n")

    print(f"Alice is missing: {achievements_set.difference(alice)}")
    print(f"Bob is missing: {achievements_set.difference(bob)}")
    print(f"Charlie is missing: {achievements_set.difference(charlie)}")
    print(f"Dylan is missing: {achievements_set.difference(dylan)}")


if __name__ == "__main__":
    main()
