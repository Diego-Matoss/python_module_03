#!/usr/bin/env python3

import typing
import random


def gen_event() -> typing.Generator[tuple[str, str], None, None]:
    players = ["alice", "bob", "charlie", "dylan"]
    actions = ["run", "eat", "sleep", "grab",
               "move", "climb", "swim", "release", "use"]

    while True:
        yield (random.choice(players), random.choice(actions))


def consume_event(
        event_list: list[tuple[str, str]]
        ) -> typing.Generator[tuple[str, str], None, None]:
    while len(event_list) != 0:
        index = random.randint(0, len(event_list) - 1)
        item = event_list[index]
        del event_list[index]
        yield item


def main() -> None:
    print("=== Game Data Stream Processor ===")

    events = gen_event()

    for i in range(1000):
        event = next(events)
        print(f"Event {i}: Player {event[0]} did action {event[1]}")

    tuples = [next(events) for _ in range(10)]

    print(f"Built list of 10 events: {tuples}")

    for event in consume_event(tuples):
        print(f"Got event from list: {event}")
        print(f"Remains in list: {tuples}")


if __name__ == "__main__":
    main()
