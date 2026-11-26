"""Solution de l'acte 1 - integrity.py"""

import hashlib
import pathlib


def sha256_of(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()


def verify(path: str, expected_hash_path: str) -> None:
    expected = pathlib.Path(expected_hash_path).read_text().strip()
    actual = sha256_of(path)
    if actual != expected:
        raise ValueError(f"Intégrité compromise : {path}")
