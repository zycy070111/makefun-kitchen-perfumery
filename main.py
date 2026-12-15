"""A small inspired-by perfume recipe. Stdlib only."""

import os
from pathlib import Path

TEXT = """Kitchen Perfumery: a sweet iris-vanilla perfume, inspired by La Vie Est Belle's public notes (an original recipe, not its proprietary formula). Makes 50 g.
Weigh into a clean glass bottle: blackcurrant bud absolute 0.6 g, pear accord 1.2 g, iris butter 1.0 g, jasmine absolute 0.8 g, orange blossom absolute 0.6 g, praline accord 1.8 g, vanilla absolute 1.5 g, patchouli essential oil 0.7 g, tonka absolute 0.8 g (9.0 g total). Add perfumer's alcohol 41.0 g.
Cap and shake 1 minute. Store dark and cool 3-4 weeks, shaking daily for the first week; the harsh edges soften as it macerates. Rest 2 days, filter through a coffee filter into a spray bottle, and label with the date.
Safety: patch-test on your inner elbow and wait 24 hours before wearing; stop if it irritates."""
MAX_CHARS = 800


def validate(text: str = TEXT) -> None:
    if not text.strip():
        raise ValueError("entry text is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    if "patch-test" not in text:
        raise ValueError("missing patch-test safety note")
    for amount in ("9.0 g total", "41.0 g", "50 g"):
        if amount not in text:
            raise ValueError(f"recipe amounts must add up; missing {amount}")
    if not text.rstrip().endswith("stop if it irritates."):
        raise ValueError("entry must close with the patch-test safety note")


def main() -> None:
    validate()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
