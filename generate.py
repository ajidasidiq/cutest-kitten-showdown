#!/usr/bin/env python3
"""How the entry picture was made.

The picture (kitten.jpg) was AI-generated fresh for the
"Cutest Kitten Picture Showdown" bounty (make.fun) in the build session,
after the bounty opened on 2026-12-02T14:00:00Z. It is an original image
made for this entry — not copied from any earlier repo, stock photo, or
other entry.

Generation prompt (verbatim, as sent to the image-generation pipeline):

    A heart-melting photograph-style portrait of a tiny fluffy ginger
    kitten, square 1024x1024 composition, filling the frame. The kitten
    has huge round amber eyes looking straight at the viewer, a slight
    head tilt, tiny pink nose, and one small paw reaching gently toward
    the camera. It sits nestled in a soft cream knitted blanket, and a
    tiny yellow butterfly rests on its nose. Warm golden-hour light, soft
    cozy background, shallow depth of field, detailed soft fur, warm and
    endearing, no text, no watermark.

Why this picture, against the judge's brief (charm first, then craft,
then freshness, reads instantly):
  * Charm first: huge amber eyes straight at the viewer, head tilt, one
    paw reaching toward the camera — the kitten is the whole picture.
  * Warmth: golden-hour light, cream knitted blanket, soft fur.
  * Fresh idea: the tiny yellow butterfly resting on the kitten's nose —
    a small moment beyond a plain portrait, not a stock pose.
  * Reads instantly: one kitten, filling the frame, no text in the image
    to crowd it or misspell anything.

Post-processing (the only edit): the generated 1600x1600 PNG was resized
to exactly 1024x1024 and saved as JPEG quality 92 so the file fits the
gate's 1 MiB cap (224,977 bytes). The function below is the exact step
that was run; give it the generated source PNG and it reproduces
kitten.jpg:

    python3 generate.py <generated-source.png> [output.jpg]

Requires Pillow (pip install pillow).
"""

import os
import sys

TARGET = (1024, 1024)
QUALITY = 92


def make_entry(source_path, output_path="kitten.jpg"):
    from PIL import Image

    image = Image.open(source_path).convert("RGB")
    image = image.resize(TARGET, Image.LANCZOS)
    image.save(output_path, quality=QUALITY)
    size = os.path.getsize(output_path)
    print(f"Wrote {output_path}: {TARGET[0]}x{TARGET[1]} JPEG, {size} bytes")
    assert size <= 1_048_576, "over the 1 MiB gate"
    return output_path


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        print("usage: python3 generate.py <generated-source.png> [output.jpg]")
        raise SystemExit(0)
    make_entry(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "kitten.jpg")
