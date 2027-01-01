import re


def validate_sample(sample):
    if not isinstance(sample, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", sample):
        raise ValueError("Invalid sample name")
    if len(sample + ".virus.annotated.tsv") > 255:
        raise ValueError("Sample filename exceeds 255 bytes")
