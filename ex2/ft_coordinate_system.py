#!/usr/bin/env python3

import math


def main() -> None:
    def get_distance(p1: tuple[float, float, float],
                     p2: tuple[float, float, float]) -> float:
        x1 = p1[0]
        y1 = p1[1]
        z1 = p1[2]

        x2 = p2[0]
        y2 = p2[1]
        z2 = p2[2]

        return (math.sqrt((x2-x1) ** 2 + (y2-y1) ** 2 + (z2-z1) ** 2))

    def get_player_pos(pos: str) -> tuple[float, float, float]:

        print(f"Get a {pos} set of coordinates")
        enter_coord = "Enter new coordinates as floats in format 'x,y,z': "

        while True:
            coordinates = input(enter_coord).split(",")
            if len(coordinates) != 3:
                print("Invalid syntax")
            else:
                try:
                    x = float(coordinates[0].strip())
                    y = float(coordinates[1].strip())
                    z = float(coordinates[2].strip())
                except ValueError as e:
                    for coordinate in coordinates:
                        try:
                            float(coordinate.strip())
                        except ValueError:
                            print(f"Error in value "
                                  f"'{coordinate.strip()}': {e}")
                            break
                    continue

                return (x, y, z)

    print("=== Game Coordinate System ===\n")

    first_tuple = get_player_pos("first")
    print(f"Got a first tuple: "
          f"({first_tuple[0]}, {first_tuple[1]}, {first_tuple[2]})")
    print(f"It includes: X={first_tuple[0]}, "
          f"Y={first_tuple[1]}, Z={first_tuple[2]}")

    print(f"Distance to center: {get_distance(first_tuple, (0, 0, 0)):.4f}\n")
    second_tuple = get_player_pos("second")
    print(f"Distance between the 2 sets of coordinates: "
          f"{get_distance(first_tuple, second_tuple):.4f}")


if __name__ == "__main__":
    main()
