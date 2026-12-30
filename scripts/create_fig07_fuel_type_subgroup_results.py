"""Compose fuel-type subgroup diagnostics into report Figure 7.

This presentation-only script reads the existing fitted-line and residual PNGs
without rerunning, regenerating, or modifying any analysis output.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUT_PATH = PROJECT_ROOT / "paper" / "report_figures" / "fig07_fuel_type_subgroup_results.png"
PANELS = (
    ("(a) Highway — fitted relationships", "fuel_type_fitted_line_fuel_consumption_hwy_l_100_km.png"),
    ("(b) City — fitted relationships", "fuel_type_fitted_line_fuel_consumption_city_l_100_km.png"),
    ("(c) Combined — fitted relationships", "fuel_type_fitted_line_fuel_consumption_comb_l_100_km.png"),
    ("(d) Highway — residuals", "fuel_type_residuals_fuel_consumption_hwy_l_100_km.png"),
    ("(e) City — residuals", "fuel_type_residuals_fuel_consumption_city_l_100_km.png"),
    ("(f) Combined — residuals", "fuel_type_residuals_fuel_consumption_comb_l_100_km.png"),
)
GROUPING_NOTE = "Original plot notation: (1) = fuel type E; (2) = non-E (Z, D, X, N)."

SCALE = 1.5
COLUMNS = 3
OUTER_MARGIN = 30
GUTTER = 20
NOTE_HEIGHT = 38
NOTE_GAP = 12
LABEL_HEIGHT = 44
LABEL_FONT_SIZE = 23
NOTE_FONT_SIZE = 21


def _font(size: int) -> ImageFont.FreeTypeFont:
    """Return a portable, readable sans-serif font."""
    for font_path in (
        "/System/Library/Fonts/Helvetica.ttc",
        "/System/Library/Fonts/Supplemental/Arial.ttf",
    ):
        if Path(font_path).is_file():
            return ImageFont.truetype(font_path, size)
    return ImageFont.load_default()


def _resized_panel(source_path: Path, panel_size: tuple[int, int]) -> Image.Image:
    """Resize proportionally and center a source plot in an equal-size box."""
    with Image.open(source_path) as source:
        source = source.convert("RGB")
        scale = min(panel_size[0] / source.width, panel_size[1] / source.height)
        resized = source.resize(
            (round(source.width * scale), round(source.height * scale)),
            Image.Resampling.LANCZOS,
        )

    panel = Image.new("RGB", panel_size, "white")
    offset = ((panel_size[0] - resized.width) // 2, (panel_size[1] - resized.height) // 2)
    panel.paste(resized, offset)
    return panel


def main() -> None:
    source_dir = PROJECT_ROOT / "outputs" / "figures"
    source_paths = [(label, source_dir / filename) for label, filename in PANELS]
    missing = [str(path) for _, path in source_paths if not path.is_file()]
    if missing:
        raise FileNotFoundError("Missing Figure 7 source image(s):\n" + "\n".join(missing))

    source_sizes = []
    for _, source_path in source_paths:
        with Image.open(source_path) as source:
            source_sizes.append(source.size)
    panel_size = (
        round(max(width for width, _ in source_sizes) * SCALE),
        round(max(height for _, height in source_sizes) * SCALE),
    )

    rows = (len(source_paths) + COLUMNS - 1) // COLUMNS
    row_height = LABEL_HEIGHT + panel_size[1]
    grid_top = OUTER_MARGIN + NOTE_HEIGHT + NOTE_GAP
    canvas_width = 2 * OUTER_MARGIN + COLUMNS * panel_size[0] + (COLUMNS - 1) * GUTTER
    canvas_height = grid_top + rows * row_height + (rows - 1) * GUTTER + OUTER_MARGIN
    figure = Image.new("RGB", (canvas_width, canvas_height), "white")
    draw = ImageDraw.Draw(figure)
    label_font = _font(LABEL_FONT_SIZE)
    note_font = _font(NOTE_FONT_SIZE)
    draw.text((OUTER_MARGIN, OUTER_MARGIN), GROUPING_NOTE, fill="black", font=note_font)

    for index, (label, source_path) in enumerate(source_paths):
        row, column = divmod(index, COLUMNS)
        x = OUTER_MARGIN + column * (panel_size[0] + GUTTER)
        y = grid_top + row * (row_height + GUTTER)
        draw.text((x, y), label, fill="black", font=label_font)
        figure.paste(_resized_panel(source_path, panel_size), (x, y + LABEL_HEIGHT))

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    figure.save(OUTPUT_PATH, format="PNG", optimize=True)
    print(f"Wrote {OUTPUT_PATH} ({canvas_width} x {canvas_height} px)")


if __name__ == "__main__":
    main()
