from pathlib import Path


def validate(staged, image):
    if not isinstance(image, (str, Path)) or not Path(image).is_absolute() or not Path(image).name:
        raise ValueError("Pass an absolute image path")
    for name, value in staged.items():
        if value is None or (isinstance(value, str) and not value.strip()):
            raise ValueError(f"Missing input {name}")
