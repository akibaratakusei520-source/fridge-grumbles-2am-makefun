"""What the Fridge Grumbles at 2 AM — one-line complaint entry.

The fridge has watched the same person open its door all night,
hoping the contents have respawned. They have not.
"""

LINE = (
    "Stop opening me every ten minutes like new snacks will spawn; "
    "I'm a fridge, not a loot box, and the leftovers are judging you too."
)


def main() -> None:
    assert 1 <= len(LINE) <= 139, len(LINE)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
