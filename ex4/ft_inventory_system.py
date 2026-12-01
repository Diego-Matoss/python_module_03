#!/usr/bin/env python3

import sys


def percentages(inventory: dict[str, int]) -> None:
    total_items = sum(inventory.values())
    for item_name in inventory.keys():
        percentage = (inventory[item_name] / total_items) * 100
        print(f"Item {item_name} represents {percentage:.1f}%")


def item_abundancy(inventory: dict[str, int]) -> None:
    current_amount = None
    current_item = None
    for item_name in inventory.keys():
        if current_amount is None or inventory[item_name] > current_amount:
            current_amount = inventory[item_name]
            current_item = item_name
    print(f"Item most abundant: {current_item} with quantity {current_amount}")

    current_amount = None
    current_item = None
    for item_name in inventory.keys():
        if current_amount is None or inventory[item_name] < current_amount:
            current_amount = inventory[item_name]
            current_item = item_name
    print(f"Item least abundant: {current_item} "
          f"with quantity {current_amount}")


def main() -> None:
    print("=== Inventory System Analysis ===")
    inventory = {}

    for arg in sys.argv[1:]:
        colon_pos = -1
        i = 0
        for char in arg:
            if char == ":":
                colon_pos = i
                break
            i += 1
        if colon_pos <= 0 or colon_pos == len(arg) - 1:
            print(f"Error - invalid parameter '{arg}'")
            continue
        key = arg[:colon_pos]
        value_str = arg[colon_pos + 1:]

        if key in inventory:
            print(f"Redundant item '{key}' - discarding")
            continue

        try:
            amount = int(value_str)
        except ValueError as e:
            print(f"Quantity error for '{key}': {e}")
            continue

        if amount < 0:
            print(f"Negative quantity error for '{key}': {amount}")
            continue
        inventory.update({key: amount})

    print(f"Got inventory: {inventory}")
    print(f"Item list: {list(inventory.keys())}")
    total = sum(inventory.values())
    print(f"Total quantity of the {len(inventory)} items: {total}")
    if len(inventory) > 0 and total > 0:
        percentages(inventory)
        item_abundancy(inventory)

    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    main()
