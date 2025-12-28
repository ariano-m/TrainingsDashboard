# Python standard library
import argparse
import random

# Custom libs
from use_enums import *
import pages

# Third party packages
from nicegui import ui


random.seed(42)

def main(args) -> None:
    pages.home.experiments_path = args.path
    ui.run(storage_secret="1234")

if __name__ in {"__main__", "__mp_main__"}:
    parser = argparse.ArgumentParser(description="path for reading all trainings")
    parser.add_argument(
        "path",
        type=str,
        help="path for reading all trainings"
    )

    args = parser.parse_args()
    main(args)
