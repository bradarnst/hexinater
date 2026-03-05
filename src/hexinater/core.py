from __future__ import annotations

import math
from typing import Iterable, Literal

from PIL import Image, ImageColor, ImageDraw

Orientation = Literal["pointy", "flat"]


def validate_positive_int(value: int, name: str) -> int:
    if value <= 0:
        raise ValueError(f"{name} must be greater than 0")
    return value


def parse_line_color(color: str) -> tuple[int, int, int]:
    try:
        rgb = ImageColor.getrgb(color)
    except ValueError as exc:
        raise ValueError(f"Invalid line color: {color}") from exc

    if len(rgb) == 4:
        return rgb[:3]
    return rgb


def hex_vertices(cx: float, cy: float, size: int, orientation: Orientation) -> list[tuple[float, float]]:
    radius = size / math.sqrt(3)
    offset = -30 if orientation == "pointy" else 0
    points: list[tuple[float, float]] = []
    for i in range(6):
        angle = math.radians((60 * i) + offset)
        points.append((cx + (radius * math.cos(angle)), cy + (radius * math.sin(angle))))
    return points


def grid_centers(width: int, height: int, size: int, orientation: Orientation) -> Iterable[tuple[float, float]]:
    radius = size / math.sqrt(3)
    if orientation == "pointy":
        horizontal_step = size
        vertical_step = (math.sqrt(3) / 2) * size

        row = -2
        while True:
            cy = row * vertical_step
            if cy > height + (2 * radius):
                break

            x_offset = (row & 1) * (horizontal_step / 2)
            cx = (-2 * horizontal_step) + x_offset
            while cx <= width + (2 * horizontal_step):
                yield (cx, cy)
                cx += horizontal_step
            row += 1
    else:
        horizontal_step = (math.sqrt(3) / 2) * size
        vertical_step = size

        col = -2
        while True:
            cx = col * horizontal_step
            if cx > width + (2 * radius):
                break

            y_offset = (col & 1) * (vertical_step / 2)
            cy = (-2 * vertical_step) + y_offset
            while cy <= height + (2 * vertical_step):
                yield (cx, cy)
                cy += vertical_step
            col += 1


def grid_steps(size: int, orientation: Orientation) -> tuple[float, float]:
    if orientation == "pointy":
        return (size, (math.sqrt(3) / 2) * size)
    return ((math.sqrt(3) / 2) * size, size)


def overlay_hex_grid(
    image: Image.Image,
    hex_size: int,
    line_width: int = 3,
    line_color: str = "black",
    orientation: Orientation = "flat",
    offset_x: float = 0.0,
    offset_y: float = 0.0,
) -> Image.Image:
    validate_positive_int(hex_size, "hex size")
    validate_positive_int(line_width, "line width")
    color_rgb = parse_line_color(line_color)

    width, height = image.size
    base = image.convert("RGBA")
    overlay = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)

    color = (color_rgb[0], color_rgb[1], color_rgb[2], 255)
    for center_x, center_y in grid_centers(width, height, hex_size, orientation):
        vertices = hex_vertices(center_x + offset_x, center_y + offset_y, hex_size, orientation)
        draw.polygon(vertices, outline=color, width=line_width)

    return Image.alpha_composite(base, overlay)
