"""Entry point: python -m src <command>."""

import fire

from src.cli import Cli

if __name__ == "__main__":
    fire.Fire(Cli)
