"""Shiba barista, latte art sprint.

Entry program for the make.fun shiba barista bounty: it places the
shipped square picture where the judge expects to find it. The
cream Shiba in a green apron is locked in on the latte-art heart;
nothing else in the cafe exists until the pour is done.
"""

from os import environ
from pathlib import Path
from shutil import copyfile


def deliver_picture() -> Path:
    picture = Path(__file__).resolve().with_name("shiba.jpg")
    destination_dir = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination_dir.mkdir(parents=True, exist_ok=True)
    destination = destination_dir / "entry.png"
    copyfile(picture, destination)
    return destination


if __name__ == "__main__":
    deliver_picture()
