# hexinater

Overlay a configurable hex grid onto a JPG or PNG image.

## Install

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
```

## Usage

```bash
hexinater INPUT [OUTPUT] --hex-size N [--line-width 2] [--line-color "#333333"] [--orientation pointy|flat] [--offset-x 0] [--offset-y 0] [--format jpg|png]
```

### Examples

```bash
# Default output: <cwd>/<input_stem>-hex.jpg
hexinater map.jpg --hex-size 48

# Explicit PNG output
hexinater map.png map-hex.png --hex-size 64 --line-width 2 --line-color "#222222"

# Force output format
hexinater map.jpg out.png --hex-size 52 --format png
```

## Notes

- `--hex-size` is required.
- Defaults: `--line-width 2`, `--line-color #333333`, `--orientation flat`, `--offset-x 0`, `--offset-y 0`.
- Input must be `.jpg`, `.jpeg`, or `.png`.
- If `OUTPUT` is omitted, file is written to the current working directory.
- Successful runs print a short report with image dimensions, hex size, estimated hexes across/down, line color, and offsets.
- Tip: Add an alias so you can quickly jump into the project with the virtual environment active:
  `alias hexup='cd /home/brad/gaming/hexinater && source .venv/bin/activate'`

## Tests

```bash
pytest
```
