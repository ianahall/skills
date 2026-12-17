"""Shared offline export helpers. Each installable skill ships its own copy."""
import hashlib
import json
import os
import re
import tempfile
from pathlib import Path


def fields(source, required, optional=""):
    """Select only explicitly permitted text fields. Never pass through raw objects."""
    if not isinstance(source, dict):
        raise ValueError("Expected an object")
    result = {}
    for key in required.split() + [k for k in optional.split() if k in source]:
        value = source.get(key)
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"Expected nonempty text for {key}")
        result[key] = value
    return result


def payload(data):
    # Derive the fallback ID from public content, never from filenames or private inputs.
    if "roundId" not in data:
        visible = json.dumps(data, sort_keys=True).encode("utf-8")
        data["roundId"] = hashlib.sha256(visible).hexdigest()[:10]
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,63}", data["roundId"]):
        raise ValueError("Use a short roundId such as signup-r02 (letters, digits, . _ -)")
    return json.dumps(data, ensure_ascii=True, allow_nan=False).replace("<", r"\u003c")


def write_page(output, page, marker, replace):
    if output.suffix.lower() != ".html":
        raise ValueError("Choose an .html output")
    if not page.startswith(marker):
        raise ValueError("Unexpected preview template")
    output.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    if output.is_symlink():
        raise ValueError("Refusing a symbolic link as output")
    if not output.exists():
        fd = os.open(output, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, "w", encoding="utf-8") as stream:
            stream.write(page)
        return
    if not replace:
        raise ValueError("Output exists. Choose a new file or pass --replace for a working preview")
    if not output.is_file():
        raise ValueError("Expected a regular file")
    with output.open("rb") as stream:
        if stream.read(len(marker)) != marker.encode("ascii"):
            raise ValueError("Only this skill's generated previews can be replaced")
    temp = tempfile.NamedTemporaryFile(dir=output.parent, delete=False, mode="w", encoding="utf-8")
    try:
        with temp:
            temp.write(page)
        os.replace(temp.name, output)
    finally:
        if Path(temp.name).exists():
            Path(temp.name).unlink()
