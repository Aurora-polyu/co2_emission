"""Compose the six predictor histograms into report Figure 1.

This is a presentation-only layer: it reads the existing PNGs in ``outputs/figures/``
without modifying them and writes the composite to ``paper/report_figures/``.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUT_PATH = PROJECT_ROOT / "paper" / "report_figures" / "fig01_predictor_distributions.png"
PANELS = (
    ("(a) Engine Size", "histogram_engine_size_l.png"),
    ("(b) Cylinders", "histogram_cylinders.png"),
    ("(c) City Fuel Consumption", "histogram_fuel_consumption_city_l_100_km.png"),
    ("(d) Highway Fuel Consumption", "histogram_fuel_consumption_hwy_l_100_km.png"),
    ("(e) Combined Fuel Consumption", "histogram_fuel_consumption_comb_l_100_km.png"),
    ("(f) Combined Fuel Consumption (mpg)", "histogram_fuel_consumption_comb_mpg.png"),
)

SCALE = 1.4
COLUMNS = 3
OUTER_MARGIN = 26
GUTTER = 18
LABEL_HEIGHT = 42
LABEL_FONT_SIZE = 24


def _label_font() -> ImageFont.FreeTypeFont:
    """Return a portable, readable sans-serif font for panel labels."""
    for font_path in (
        "/System/Library/Fonts/Helvetica.ttc",
        "/System/Library/Fonts/Supplemental/Arial.ttf",
    ):
        if Path(font_path).is_file():
            return ImageFont.truetype(font_path, LABEL_FONT_SIZE)
    return ImageFont.load_default()


def main() -> None:
    source_dir = PROJECT_ROOT / "outputs" / "figures"
    source_paths = [(label, source_dir / filename) for label, filename in PANELS]
    missing = [str(path) for _, path in source_paths if not path.is_file()]
    if missing:
        raise FileNotFoundError("Missing Figure 1 source image(s):\n" + "\n".join(missing))

    with Image.open(source_paths[0][1]) as first:
        panel_width = round(first.width * SCALE)
        panel_height = round(first.height * SCALE)

    canvas_width = 2 * OUTER_MARGIN + COLUMNS * panel_width + (COLUMNS - 1) * GUTTER
    rows = (len(source_paths) + COLUMNS - 1) // COLUMNS
    row_height = LABEL_HEIGHT + panel_height
    canvas_height = 2 * OUTER_MARGIN + rows * row_height + (rows - 1) * GUTTER
    figure = Image.new("RGB", (canvas_width, canvas_height), "white")
    draw = ImageDraw.Draw(figure)
    font = _label_font()

    for index, (label, source_path) in enumerate(source_paths):
        row, column = divmod(index, COLUMNS)
        x = OUTER_MARGIN + column * (panel_width + GUTTER)
        y = OUTER_MARGIN + row * (row_height + GUTTER)
        draw.text((x, y), label, fill="black", font=font)

        with Image.open(source_path) as source:
            panel = source.convert("RGB").resize(
                (panel_width, panel_height), Image.Resampling.LANCZOS
            )
        figure.paste(panel, (x, y + LABEL_HEIGHT))

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    figure.save(OUTPUT_PATH, format="PNG", optimize=True)
    print(f"Wrote {OUTPUT_PATH} ({canvas_width} x {canvas_height} px)")


if __name__ == "__main__":
    main()
