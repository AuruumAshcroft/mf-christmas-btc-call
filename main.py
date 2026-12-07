"""Christmas Day Bitcoin Call entry for make.fun.

Writes one short English Bitcoin outlook ending with a concrete
Christmas Day 2026 price prediction to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Stdlib only, deterministic, no network,
no file reads outside this repository.
"""

import os

ENTRY = (
    "Bitcoin trades near $47,000 on 7 December, rebounding from a $40,953 "
    "weekend low, the lowest since January 2024, after fears AI could crack "
    "current encryption. It sits about 63% below its 6 October 2025 high "
    "near $126,000, up 7.4% in a day but down 22.6% in a week.\n"
    "\n"
    "Three drivers matter into year-end. First, the AI-encryption fear "
    "premium: if it keeps unwinding, the bounce holds; a new warning brings "
    "sellers back. Second, spot ETF flows, the marginal buyer or seller. "
    "Third, year-end positioning: tax-loss selling against dip-buying in "
    "thin holiday liquidity.\n"
    "\n"
    "Assumes no fresh encryption scare and no ETF outflow wave. The call "
    "fails if BTC closes a day below $41,000, or a new AI-encryption "
    "headline breaks the bounce.\n"
    "\n"
    "Christmas Day 2026 call: $48,000. Range $42,000-$54,000. "
    "Confidence 55%."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
