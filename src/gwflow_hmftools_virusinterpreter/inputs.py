import json
from importlib.resources import files
from pathlib import Path


def resolve_image(image):
    if image is None:
        manifest = json.loads(files(__package__).joinpath("image-manifest.json").read_text())
        if not manifest:
            raise ValueError("No released image in this build. Supply an absolute SIF path via image=")
        return manifest["runtime"]["registry_ref"]
    if not isinstance(image, (str, Path)) or not Path(image).is_absolute() or not Path(image).name:
        raise ValueError("Pass an absolute image path")
    return Path(image)


def validate(staged):
    for name, value in staged.items():
        if value is None or (isinstance(value, str) and not value.strip()):
            raise ValueError(f"Missing input {name}")
