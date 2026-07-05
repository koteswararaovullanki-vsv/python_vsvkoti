"""Basic Python starter program."""

from __future__ import annotations

from typing import List


def greet(names: List[str]) -> None:
    """Print a greeting for each name."""
    for name in names:
        print(f"Hello, {name}! Welcome to Python development.")


def main() -> None:
    names = ["Developer", "Learner", "Participant"]
    greet(names)


if __name__ == "__main__":
    main()
