"""Entry point for the ModMatch command-line application."""

import sys

from src.cli import run
from src.data_loader import DataError


def main():
    try:
        run()
    except DataError as error:
        sys.exit(f"Could not load the modification data. {error}")
    # Ctrl+C and Ctrl+D are normal ways to leave a prompt, not crashes.
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")


if __name__ == "__main__":
    main()
