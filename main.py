"""Write one loading screen tip for surviving everyday adult life."""

import os

TIP = (
    "Tip: Respect the laundry chair, your save point for clothes "
    "too clean to wash and too worn to put away."
)


def main() -> None:
    assert 1 <= len(TIP) <= 160
    assert len(TIP.split()) <= 25
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(TIP + "\n")


if __name__ == "__main__":
    main()
