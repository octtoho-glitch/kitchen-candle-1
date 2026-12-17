import os

# Original inspired-by blend from public notes only; fragrance split sums to 16 g.
TEXT = (
    "Mahogany Teakwood, inspired-by (original blend from the public notes only). "
    "For one 220 g candle in a 70 mm jar: 200 g soy wax; fragrance 16 g (8% of wax weight) = "
    "mahogany 6 g + black teakwood 5 g + dark oak 3 g + frosted lavender 2 g; one cotton wick sized for a 70 mm jar (about 2 g), tabbed and centred. "
    "1) Melt wax in a double boiler to 70°C; never over direct heat. "
    "2) Off the heat, cool to 55°C, add all 16 g fragrance, stir slowly 2 minutes (check: it should smell woody first, lavender last; if lavender shouts, next batch move 1 g from lavender to oak). "
    "3) Pour at 50°C down the jar wall, tap out bubbles, leave undisturbed 24 hours. "
    "4) Cure 7 days before first burn (14 is better); trim wick to 5 mm. "
    "Safety: burn on a heatproof surface, max 4 hours at a time, never unattended or near curtains, stop with 10 mm wax left."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
