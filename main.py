import os

ENTRY = """Mahogany Teakwood, inspired-by (my own blend from the public notes\u2014not the proprietary formula)
One 200 g candle in a 70 mm heatproof jar.
You need: 182 g soy container wax; 18 g fragrance oils (9% load): 7 g rich mahogany, 5 g black teakwood, 3.5 g dark oak, 2.5 g frosted lavender; 1 tabbed CD-12 cotton wick (about 1 g).
1. Stick the wick dead-centre; warm the jar at 50\u00b0C for 10 minutes, set on a heatproof mat.
2. Melt the wax in a jug in a water bath to 78\u00b0C, stirring; never use a direct flame.
3. Off the heat, cool to 62\u00b0C, add all the fragrance, and stir slowly 2 full minutes so it binds, not pools.
4. Pour at 57\u00b0C in one slow stream, leaving 12 mm headspace; centre the wick with a peg. Rest undisturbed 24 hours.
5. Cure lidded 10\u201314 days before burning: the woods deepen, the lavender stays a cool top note.
Safety: trim the wick to 5 mm before every burn, burn at most 4 hours away from drafts on a heatproof surface, never leave it lit unattended, and stop with 10 mm of wax left."""


def main():
    assert 1 <= len(ENTRY) <= 1000 and ENTRY.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
