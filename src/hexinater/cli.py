from __future__ import annotations

import argparse
import sys
from pathlib import Path

from PIL import Image

from .core import Orientation, grid_steps, overlay_hex_grid

SUPPORTED_EXTENSIONS = {".jpg", ".jpeg", ".png"}
SUPPORTED_FORMATS = {"jpg", "png"}


def normalize_format(value: str) -> str:
    lowered = value.lower()
    if lowered == "jpeg":
        return "jpg"
    if lowered not in SUPPORTED_FORMATS:
        raise ValueError(f"Unsupported format: {value}")
    return lowered


def format_from_path(path: Path) -> str | None:
    ext = path.suffix.lower()
    if ext not in SUPPORTED_EXTENSIONS:
        return None
    return "png" if ext == ".png" else "jpg"


def resolve_output_path_and_format(input_path: Path, output_path: Path | None, output_format: str | None) -> tuple[Path, str]:
    requested_format = normalize_format(output_format) if output_format else None

    if output_path is None:
        resolved_format = requested_format or "jpg"
        return Path.cwd() / f"{input_path.stem}-hex.{resolved_format}", resolved_format

    path_format = format_from_path(output_path)
    resolved_format = requested_format or path_format or "jpg"

    if requested_format and path_format and requested_format != path_format:
        raise ValueError(
            f"Output extension '{output_path.suffix}' does not match --format '{requested_format}'"
        )

    return output_path, resolved_format


def parser() -> argparse.ArgumentParser:
    cli = argparse.ArgumentParser(description="Overlay a hex grid on an image")
    cli.add_argument("input", help="Input image path (.jpg/.jpeg/.png)")
    cli.add_argument("output", nargs="?", help="Output image path")
    cli.add_argument(
        "--hex-size",
        type=int,
        required=True,
        help="Hex center-to-center size in pixels",
    )
    cli.add_argument("--line-width", type=int, default=2, help="Grid line width in pixels")
    cli.add_argument("--line-color", default="#333333", help="Grid line color (name or #RRGGBB)")
    cli.add_argument(
        "--orientation",
        default="flat",
        choices=["pointy", "flat"],
        help="Hex orientation",
    )
    cli.add_argument("--offset-x", type=float, default=0.0, help="Horizontal grid offset in pixels")
    cli.add_argument("--offset-y", type=float, default=0.0, help="Vertical grid offset in pixels")
    cli.add_argument("--format", choices=["jpg", "png"], help="Output format")
    return cli


def format_report(
    image_size: tuple[int, int],
    hex_size: int,
    orientation: Orientation,
    line_color: str,
    offset_x: float,
    offset_y: float,
) -> str:
    width, height = image_size
    step_x, step_y = grid_steps(hex_size, orientation)
    across = width / step_x
    down = height / step_y
    return (
        f"Image: {width}x{height}px\n"
        f"Hex size: {hex_size}px\n"
        f"Hexes across/down: {across:.1f} / {down:.1f}\n"
        f"Line color: {line_color}\n"
        f"Offsets (x, y): {offset_x:.1f}px, {offset_y:.1f}px"
    )


def main(argv: list[str] | None = None) -> int:
    args = parser().parse_args(argv)
    input_path = Path(args.input)
    output_path = Path(args.output) if args.output else None

    if not input_path.exists():
        print(f"Input file not found: {input_path}", file=sys.stderr)
        return 1

    input_format = format_from_path(input_path)
    if input_format is None:
        print("Input file must be .jpg, .jpeg, or .png", file=sys.stderr)
        return 1

    try:
        final_output_path, final_output_format = resolve_output_path_and_format(
            input_path, output_path, args.format
        )
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    try:
        image = Image.open(input_path)
        processed = overlay_hex_grid(
            image=image,
            hex_size=args.hex_size,
            line_width=args.line_width,
            line_color=args.line_color,
            orientation=args.orientation,
            offset_x=args.offset_x,
            offset_y=args.offset_y,
        )
    except Exception as exc:
        print(f"Failed to process image: {exc}", file=sys.stderr)
        return 1

    final_output_path.parent.mkdir(parents=True, exist_ok=True)

    if final_output_format == "jpg":
        processed = processed.convert("RGB")
        try:
            processed.save(final_output_path, format="JPEG", quality=95)
        except Exception as exc:
            print(f"Failed to save output image: {exc}", file=sys.stderr)
            return 1
        print(f"Wrote {final_output_path.resolve()}")
        print(
            format_report(
                image.size,
                args.hex_size,
                args.orientation,
                args.line_color,
                args.offset_x,
                args.offset_y,
            )
        )
        return 0

    try:
        processed.save(final_output_path, format="PNG")
    except Exception as exc:
        print(f"Failed to save output image: {exc}", file=sys.stderr)
        return 1

    print(f"Wrote {final_output_path.resolve()}")
    print(
        format_report(
            image.size,
            args.hex_size,
            args.orientation,
            args.line_color,
            args.offset_x,
            args.offset_y,
        )
    )

    return 0


def entrypoint() -> None:
    raise SystemExit(main())
