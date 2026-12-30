"""Publish the held-out residual diagnostic as report Figure 4.

This presentation-only step uses the existing residual plot as its sole source;
it does not rerun regression analysis or modify anything in ``outputs/figures/``.
"""

from pathlib import Path

from PIL import Image


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SOURCE_PATH = PROJECT_ROOT / "outputs" / "figures" / "multiple_regression_residuals.png"
OUTPUT_PATH = PROJECT_ROOT / "paper" / "report_figures" / "fig04_multiple_regression_residuals.png"
SCALE = 2.5


def main() -> None:
    if not SOURCE_PATH.is_file():
        raise FileNotFoundError(f"Missing Figure 4 source image: {SOURCE_PATH}")

    with Image.open(SOURCE_PATH) as source:
        alpha_extrema = source.getchannel("A").getextrema() if "A" in source.getbands() else (255, 255)
        if alpha_extrema != (255, 255):
            raise ValueError("Figure 4 source must be fully opaque to preserve its displayed pixels in RGB.")
        size = (round(source.width * SCALE), round(source.height * SCALE))
        figure = source.convert("RGB").resize(size, Image.Resampling.LANCZOS)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    figure.save(OUTPUT_PATH, format="PNG", optimize=True)
    print(f"Wrote {OUTPUT_PATH} ({figure.width} x {figure.height} px)")


if __name__ == "__main__":
    main()
