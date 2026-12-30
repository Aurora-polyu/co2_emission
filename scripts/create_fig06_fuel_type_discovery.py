"""Compose the fuel-type discovery plots into report Figure 6.

The script is presentation-only: it reads existing scatter-plot PNGs and does
not regenerate data, groupings, or analyses.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUT_PATH = PROJECT_ROOT / "paper" / "report_figures" / "fig06_fuel_type_discovery.png"
PANELS = (
    ("(a) Fuel-type structure in City Fuel Consumption", "fuel_type_city_scatter.png"),
    (
        "(b) E vs non-E structure in Combined Fuel Consumption",
        "fuel_type_scatter_fuel_consumption_comb_l_100_km.png",
    ),
)

SCALE = 1.8
OUTER_MARGIN = 30
GUTTER = 24
LABEL_HEIGHT = 50
LABEL_FONT_SIZE = 25


def _label_font() -> ImageFont.FreeTypeFont:
    """Return a portable, readable sans-serif font for panel labels."""
    for font_path in (
        "/System/Library/Fonts/Helvetica.ttc",
        "/System/Library/Fonts/Supplemental/Arial.ttf",
    ):
        if Path(font_path).is_file():
            return ImageFont.truetype(font_path, LABEL_FONT_SIZE)
    return ImageFont.load_default()


def _resized_panel(source_path: Path, panel_size: tuple[int, int]) -> Image.Image:
    """Resize proportionally and center a source plot in a fixed-size panel."""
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
        raise FileNotFoundError("Missing Figure 6 source image(s):\n" + "\n".join(missing))

    source_sizes = []
    for _, source_path in source_paths:
        with Image.open(source_path) as source:
            source_sizes.append(source.size)
    panel_size = (
        round(max(width for width, _ in source_sizes) * SCALE),
        round(max(height for _, height in source_sizes) * SCALE),
    )

    canvas_width = 2 * OUTER_MARGIN + 2 * panel_size[0] + GUTTER
    canvas_height = 2 * OUTER_MARGIN + LABEL_HEIGHT + panel_size[1]
    figure = Image.new("RGB", (canvas_width, canvas_height), "white")
    draw = ImageDraw.Draw(figure)
    font = _label_font()

    for index, (label, source_path) in enumerate(source_paths):
        x = OUTER_MARGIN + index * (panel_size[0] + GUTTER)
        draw.text((x, OUTER_MARGIN), label, fill="black", font=font)
        figure.paste(_resized_panel(source_path, panel_size), (x, OUTER_MARGIN + LABEL_HEIGHT))

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    figure.save(OUTPUT_PATH, format="PNG", optimize=True)
    print(f"Wrote {OUTPUT_PATH} ({canvas_width} x {canvas_height} px)")


if __name__ == "__main__":
    main()
