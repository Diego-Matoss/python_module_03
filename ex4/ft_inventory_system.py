#!/usr/bin/env python3

import sys


class bcolors:
    WARNING = '\033[93m'
    ENDC = '\033[0m'


def main() -> None:
    print("=== Inventory System Analysis ===")
    inventory = {}
    argc = len(sys.argv)
    if argc == 1:
        print(bcolors.WARNING +
              "Error - Please provide inventory parameters." + bcolors.ENDC)
        print("Usage: python3 ft_inventory_system.py item_a:3 item_b:12")
        return
    
    for arg in sys.argv[1:]:
        colon_pos = -1
        for i in range(len(arg)):
            if arg[i] == ":":
                colon_pos = i
                break
        if colon_pos == -1 or colon_pos == len(arg) - 1:
            print(f"Error - invalid parameter '{arg}'")
            continue
        key = arg[:colon_pos]
        value_str = arg[colon_pos + 1:]

        if key == "":
            print(f"Error - invalid parameter '{arg}'")
            continue

        if key in inventory:
            print(f"Redundant item '{key}' - discarding")
            continue

        try:
            amount = int(value_str)
        except ValueError as e:
            print(f"Amount error for '{key}': {e}")
            continue

        if amount < 0:
            print(f"Negative quantity error for '{key}': {amount}")
            continue
        inventory.update({key: amount})

    print(f"Got inventory: {inventory}")
    print(f"Item list: {list(inventory.keys)}")
    total = sum(inventory.values())
    print(f"Total quantity of the {len(inventory)} items: {total}")


main()