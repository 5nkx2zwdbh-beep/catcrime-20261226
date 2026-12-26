"""Make.fun picture contest entry: wordless visual comedy of feline innocence.

Composition choices:
- Asymmetric left-to-right visual punchline: the proud ginger-and-white house cat
  anchors the left third in an upright, regal silhouette, while the overturned
  terracotta flowerpot and spilled houseplant occupy the center-right.
- Instant cause-and-effect framing: the cat's right front paw remains raised
  mid-air with clean breathing room directly beside the fallen pot's base,
  freezing the exact moment after the shove while the cat's head tilts slightly
  away with blissfully closed, serene eyes and an angelic smile.
- Geometric humor in the soil spill: dark potting soil with pale perlite flecks
  sweeps out of the pot's mouth in a graceful, absurdly clean parabolic arc
  across the honey-oak floorboards, contrasting the neatness of the crime with
  the cat's spotless poise.
- Lighting as silent irony: a warm diagonal window sunbeam falls across the
  plaster wall and forms a soft golden halo directly behind the cat's serene
  head, amplifying the wordless comedy with zero text or captions.
"""

from pathlib import Path
import os
import shutil
import struct

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_SIZE_BYTES = 1024 * 1024  # 1 MiB
MAX_DIMENSION = 1024


def validate_png(path: Path) -> tuple[int, int, int]:
    """Assert path is a valid square PNG (<= 1024x1024, <= 1 MiB)."""
    assert path.is_file(), f"Missing PNG file: {path}"
    data = path.read_bytes()
    assert data.startswith(PNG_SIGNATURE), f"Invalid PNG signature in {path}"
    size = len(data)
    assert size <= MAX_SIZE_BYTES, f"PNG exceeds 1 MiB limit: {size} bytes"

    # Verify IHDR chunk header and extract big-endian width and height.
    assert len(data) >= 24 and data[12:16] == b"IHDR", f"Malformed PNG IHDR in {path}"
    width, height = struct.unpack(">II", data[16:24])
    assert width == height, f"PNG must be square, got {width}x{height}"
    assert 1 <= width <= MAX_DIMENSION, f"PNG exceeds {MAX_DIMENSION}px limit: {width}x{height}"
    return width, height, size


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.png"
    validate_png(source)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"

    if source.resolve() != destination.resolve():
        shutil.copy2(source, destination)
    validate_png(destination)
    assert destination.read_bytes() == source.read_bytes(), "Copied PNG does not match source"


if __name__ == "__main__":
    main()
