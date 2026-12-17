import os
from pathlib import Path

ENTRY = """Kitchen Perfumery: Inspired by Libre
One 30 ml bottle, 25.00 g total. Original inspired-by blend, not the proprietary formula.
Top: mandarin 0.60 g, blackcurrant 0.30 g, petitgrain 0.40 g.
Heart: lavender 1.20 g, orange blossom 0.80 g, jasmine 0.50 g.
Base: musk 0.40 g, vanilla 0.50 g, cedar 0.30 g, ambergris accord 0.20 g.
Carrier: perfumer's alcohol 19.30 g, distilled water 0.50 g.
Mix: Weigh each ingredient on a 0.01 g kitchen scale. Put base, then heart, then top materials in a clean glass jar. Add alcohol, swirl until clear, then add water and cap.
Macerate: Keep in a dark cupboard 14 days, shake gently daily. Chill 2 hours, coffee-filter into the bottle.
Patch test: Dab inside elbow, wait 24 hours. Stop if redness or itching; avoid eyes and broken skin.
"""


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().parent / "output"
        fallback.mkdir(parents=True, exist_ok=True)
        (fallback / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
