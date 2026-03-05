from __future__ import annotations

import os
from pathlib import Path

from PIL import Image

from hexinater.cli import main, parser


def _make_image(path: Path, fmt: str) -> None:
    image = Image.new("RGB", (180, 120), (140, 180, 220))
    image.save(path, format=fmt)


def _diff_ratio(img_a: Image.Image, img_b: Image.Image) -> float:
    total = img_a.size[0] * img_a.size[1]
    bytes_a = img_a.tobytes()
    bytes_b = img_b.tobytes()
    channels = len(img_a.getbands())

    diff = 0
    for i in range(0, len(bytes_a), channels):
        if bytes_a[i : i + channels] != bytes_b[i : i + channels]:
            diff += 1
    return diff / total


def test_cli_png_to_png_preserves_size_and_most_pixels(tmp_path: Path) -> None:
    input_path = tmp_path / "map.png"
    output_path = tmp_path / "map-hex.png"
    _make_image(input_path, "PNG")

    exit_code = main(
        [
            str(input_path),
            str(output_path),
            "--hex-size",
            "24",
            "--line-width",
            "2",
            "--line-color",
            "#222222",
        ]
    )
    assert exit_code == 0
    assert output_path.exists()

    src = Image.open(input_path).convert("RGBA")
    out = Image.open(output_path).convert("RGBA")
    assert src.size == out.size

    ratio = _diff_ratio(src, out)
    assert ratio > 0.01
    assert ratio < 0.35


def test_cli_jpg_to_default_output(tmp_path: Path) -> None:
    input_dir = tmp_path / "input"
    run_dir = tmp_path / "run"
    input_dir.mkdir()
    run_dir.mkdir()

    input_path = input_dir / "map.jpg"
    _make_image(input_path, "JPEG")

    old_cwd = Path.cwd()
    try:
        os.chdir(run_dir)
        exit_code = main([str(input_path), "--hex-size", "30"])
    finally:
        os.chdir(old_cwd)

    assert exit_code == 0

    output_path = run_dir / "map-hex.jpg"
    assert output_path.exists()

    src = Image.open(input_path)
    out = Image.open(output_path)
    assert src.size == out.size


def test_cli_accepts_offsets(tmp_path: Path) -> None:
    input_path = tmp_path / "map.png"
    output_path = tmp_path / "out.png"
    _make_image(input_path, "PNG")

    exit_code = main(
        [
            str(input_path),
            str(output_path),
            "--hex-size",
            "24",
            "--offset-x",
            "10",
            "--offset-y",
            "-5.5",
        ]
    )
    assert exit_code == 0
    assert output_path.exists()


def test_parser_defaults_orientation_and_offsets() -> None:
    args = parser().parse_args(["in.jpg", "--hex-size", "24"])
    assert args.orientation == "flat"
    assert args.offset_x == 0.0
    assert args.offset_y == 0.0
