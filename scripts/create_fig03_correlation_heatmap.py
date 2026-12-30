"""Publish the existing correlation heatmap as report Figure 3.

This presentation-only step never regenerates the heatmap or changes the
analysis output. It converts the fully opaque source PNG to RGB for consistent
report embedding and writes it under ``paper/report_figures/``.
"""

from pathlib import Path

from PIL import Image


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SOURCE_PATH = PROJECT_ROOT / "outputs" / "figures" / "correlation_heatmap.png"
OUTPUT_PATH = PROJECT_ROOT / "paper" / "report_figures" / "fig03_correlation_heatmap.png"


def main() -> None:
    if not SOURCE_PATH.is_file():
        raise FileNotFoundError(f"Missing Figure 3 source image: {SOURCE_PATH}")

    with Image.open(SOURCE_PATH) as source:
        alpha_extrema = source.getchannel("A").getextrema() if "A" in source.getbands() else (255, 255)
        if alpha_extrema != (255, 255):
            raise ValueError("Figure 3 source must be fully opaque to preserve its displayed pixels in RGB.")
        figure = source.convert("RGB")

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    figure.save(OUTPUT_PATH, format="PNG", optimize=True)
    print(f"Wrote {OUTPUT_PATH} ({figure.width} x {figure.height} px)")


if __name__ == "__main__":
    main()
