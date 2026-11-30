"""Entry point for the ModMatch website."""

import sys

from src.data_loader import DataError
from src.web import create_app

# Port 5000, Flask's default, is already taken by AirPlay on recent Macs.
PORT = 8000


def main():
    try:
        app = create_app()
    except DataError as error:
        sys.exit(f"Could not load the modification data. {error}")
    app.run(port=PORT)


if __name__ == "__main__":
    main()
