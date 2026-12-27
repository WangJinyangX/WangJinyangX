"""Stage only a complete set of contribution images for output or Pages."""

import sys
from pathlib import Path
from xml.etree import ElementTree


def stage(source, destination):
    images = {}
    for name in ("merged-prs.svg", "github-snake.svg", "github-snake-dark.svg"):
        path = source / name
        if path.is_symlink() or not path.is_file():
            raise ValueError(f"Expected a regular image file: {path}")
        data = path.read_bytes()
        svg = ElementTree.fromstring(data)
        artwork = ".//{*}text" if name == "merged-prs.svg" else ".//{*}rect"
        if svg.tag != "{http://www.w3.org/2000/svg}svg" or svg.find(artwork) is None:
            raise ValueError(f"Missing SVG artwork in {path}")
        images[name] = data

    destination.mkdir(parents=True)
    for name, data in images.items():
        (destination / name).write_bytes(data)


if __name__ == "__main__":
    stage(Path(sys.argv[1]), Path(sys.argv[2]))
