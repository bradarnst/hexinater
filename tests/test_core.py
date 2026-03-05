from __future__ import annotations

import math

from PIL import Image

from hexinater.core import (
    grid_centers,
    hex_vertices,
    overlay_hex_grid,
    parse_line_color,
    validate_positive_int,
)


def test_hex_vertices_returns_six_points() -> None:
    points = hex_vertices(10.0, 10.0, 8, "pointy")
    assert len(points) == 6


def test_validate_positive_int_rejects_non_positive() -> None:
    try:
        validate_positive_int(0, "hex size")
        assert False, "Expected ValueError"
    except ValueError:
        pass


def test_parse_line_color_rejects_invalid() -> None:
    try:
        parse_line_color("not-a-color")
        assert False, "Expected ValueError"
    except ValueError:
        pass


def test_overlay_changes_some_pixels_and_preserves_size() -> None:
    image = Image.new("RGB", (120, 80), (100, 150, 200))
    output = overlay_hex_grid(image, hex_size=20, line_width=3, line_color="black")

    assert output.size == image.size

    src = image.convert("RGBA")
    src_bytes = src.tobytes()
    out_bytes = output.tobytes()
    channels = len(src.getbands())

    diff_count = 0
    for i in range(0, len(src_bytes), channels):
        if src_bytes[i : i + channels] != out_bytes[i : i + channels]:
            diff_count += 1

    assert diff_count > 0


def test_hex_size_represents_center_to_center_distance() -> None:
    hex_size = 70
    centers = list(grid_centers(200, 200, hex_size, "pointy"))

    origin = centers[0]
    nearest = min(
        math.dist(origin, other)
        for other in centers[1:]
        if math.dist(origin, other) > 0.0
    )

    assert abs(nearest - hex_size) < 1e-9
