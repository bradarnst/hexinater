# Hexinater v1 Plan and Requirements

## Goal
Create a Python command-line utility that overlays a configurable hex grid on an input image and writes a new output image. The output should look identical to the original image except for the visible hex grid lines.

## v1 Requirements
- Input formats: `.jpg`, `.jpeg`, `.png`
- Output formats: `.jpg` (default) or `.png`
- Required argument: `--hex-size` (pixels, integer > 0)
- Optional arguments:
  - `--line-width` (default: `3`)
  - `--line-color` (default: `black`)
  - `--orientation` (`pointy` or `flat`, default: `flat`)
  - `--offset-x` (default: `0`)
  - `--offset-y` (default: `0`)
  - `--format` (`jpg` or `png`) for explicit output format
- Positional arguments:
  - `input` (required)
  - `output` (optional)
- If `output` is omitted, write `<cwd>/<input_stem>-hex.jpg` by default.
- Grid must cover the entire image, including edges.
- Print a concise run report with image dimensions, hex size, estimated hexes across/down, line color, and offsets.

## Non-Goals (v1)
- No web interface
- No batch processing
- No transparency/opacity tuning
- No labels/coordinates on cells

## Technical Approach
- Language: Python 3.11+
- Libraries:
  - `Pillow` for image load/save and drawing
  - `argparse` (stdlib) for CLI
  - `pytest` for tests
- Structure:
  - `src/hexinater/core.py`: pure grid-generation and overlay logic
  - `src/hexinater/cli.py`: CLI argument parsing, validation, I/O

## CLI Spec
```bash
hexinater INPUT [OUTPUT] --hex-size N \
  [--line-width 3] \
  [--line-color black] \
  [--orientation pointy|flat] \
  [--offset-x 0] \
  [--offset-y 0] \
  [--format jpg|png]
```

Examples:
```bash
hexinater map.jpg --hex-size 48
hexinater map.png map-hex.png --hex-size 64 --line-width 2 --line-color "#222222"
hexinater map.jpg out.png --hex-size 52 --format png
```

## Implementation Steps
1. Create package skeleton and entry points.
2. Implement core geometry and drawing logic in `core.py`.
3. Implement CLI and output-format resolution in `cli.py`.
4. Add tests for geometry, validation, and integration behavior.
5. Run tests and verify expected output behavior.

## Test Plan
- Unit tests:
  - Validate positive integer argument handling
  - Validate color parsing
  - Verify hex vertex generation returns six points
- Integration tests:
  - PNG input/output path: dimensions preserved, some pixels changed, most pixels unchanged
  - JPG input/output path: output file written, dimensions preserved
  - Omitted output path uses default `<cwd>/<stem>-hex.jpg`

## Acceptance Criteria
- Command succeeds for valid JPG/PNG inputs.
- Grid appears across full image area.
- Line width and color options visibly affect output.
- Default line width and color are `3` and `black`.
- Tests pass.
