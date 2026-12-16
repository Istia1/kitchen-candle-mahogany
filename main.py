import os

LINE = """Mahogany Teakwood, inspired-by kitchen candle (one 240 ml jar)
You need: 200 g soy container wax; 16 g fragrance oils total (8% load): 6 g mahogany, 5 g black teakwood, 3 g dark oak, 2 g frosted lavender; one CD-12 cotton wick (about 1 g) on a sticker; thermometer, jug, spoon.
1. Stick the wick dead-centre in the clean, dry jar; hold it upright with a peg across the rim.
2. Melt the wax in a double boiler (never direct flame) to 80 C, stirring.
3. Off the heat, cool to 65 C, add all 16 g fragrance, stir slowly 2 full minutes so it binds.
4. Cool to 57 C and pour slowly; tap the jar to free bubbles, keep the wick centred.
5. Leave 24 hours at room temperature, lid on. Cure 7 days before first burn: soy needs it for the wood to throw.
The blend: mahogany leads, teakwood and oak darken it, lavender is just the frost on top.
Safety: trim the wick to 5 mm before every burn, never burn over 4 hours or unattended, and stop when 1 cm of wax is left."""

assert 1 <= len(LINE) + 1 <= 1000, "gate: entry.txt must be 1-1000 characters"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
try:
    os.makedirs(out_dir, exist_ok=True)
except OSError:
    out_dir = "."
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
os.chmod(path, 0o644)
print(LINE)
