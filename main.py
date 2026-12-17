"""Libre-inspired kitchen perfume recipe in grams."""
from pathlib import Path

ENTRY = """Libre-inspired kitchen perfume — original blend, not the proprietary formula. One 10 g bottle.
Weigh in grams on a 0.01 g scale (cosmetic fragrance/essential oils):
Top: lavender 0.30, mandarin 0.25, blackcurrant 0.10, petitgrain 0.15.
Heart: lavender 0.20, orange blossom 0.35, jasmine 0.25.
Base: musk 0.20, vanilla 0.10, cedarwood 0.08, ambergris 0.05.
Perfumer's alcohol 7.97. Total 10.00 g.
Mix: put base, then heart, then top in a clean glass bottle; add alcohol, cap, swirl 1 minute. Macerate 14 days in a dark cupboard, swirling daily for the first 7 days; rest 2 days, then use. Bright lavender-citrus and white flowers over warm musk-vanilla cedar.
Safety: patch-test 1 drop on inner elbow, wait 24 hours; do not use if it itches or reddens; keep off broken skin and eyes."""

assert 1 <= len(ENTRY) <= 800

def main():
    out = Path("/output")
    try:
        out.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = Path("output"); out.mkdir(exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(len(ENTRY), "chars")

if __name__ == "__main__":
    main()
