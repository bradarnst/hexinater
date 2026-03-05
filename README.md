# hexinater

> Turn any overhead map image into a hex-grid-ready battlefield —
> because every great TTRPG campaign deserves better than eyeballing it.

Overlay a fully configurable hex grid onto any JPG or PNG image.
Built for tabletop RPG gaming maps (GURPS and beyond), but useful
anywhere you need a clean hex overlay — fast, automated, and no
fiddling with image editors.

---

## Why This Exists

My brother and I kept hitting the same wall: great map images, no
clean way to drop a hex grid on them without wrestling with image
editors or settling for something that didn't quite fit. So I built
the tool I wanted. If you're running GURPS, or any system that lives
and dies by hex placement, this one's for you.

---

## Features

- Overlay a hex grid on any JPG or PNG in a single command
- Configurable hex size, line width, line color, and orientation
  (pointy-top or flat-top)
- Fine-tune grid alignment with x/y offset controls
- Auto-generates output filename if you don't specify one
- Prints a summary report on each successful run (dimensions, hex
  count estimates, color, offsets)
- Supports explicit output format override (jpg or png)

---

## Requirements

- Python 3.x+
- See `pyproject.toml` for dependencies (installed automatically via
  `pip install -e .`)

---

## Installation

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
```

**Tip:** Add an alias to jump back in quickly with the virtual
environment already active:

```bash
alias hexup='cd /path/to/hexinater && source .venv/bin/activate'
```

---

## Usage

```bash
hexinater INPUT [OUTPUT] --hex-size N [OPTIONS]
```

### Options

| Flag | Description | Default |
|---|---|---|
| `--hex-size N` | Hex center-to-center size in pixels **(required)** | — |
| `--line-width N` | Grid line width in pixels | `2` |
| `--line-color HEX` | Grid line color | `#333333` |
| `--orientation` | `pointy` or `flat` top hexes | `flat` |
| `--offset-x N` | Horizontal grid offset in pixels | `0` |
| `--offset-y N` | Vertical grid offset in pixels | `0` |
| `--format` | Force output format: `jpg` or `png` | auto |

### Examples

```bash
# Quickest possible use — output lands in cwd as map-hex.jpg
hexinater map.jpg --hex-size 48

# Explicit output file, custom line style
hexinater map.png map-hex.png --hex-size 64 --line-width 2 --line-color "#222222"

# Force PNG output regardless of input format
hexinater map.jpg out.png --hex-size 52 --format png

# Pointy-top hexes (classic GURPS style) with a nudge to align the grid
hexinater dungeon.jpg --hex-size 48 --orientation pointy --offset-x 4 --offset-y 2
```

### Notes

- If `OUTPUT` is omitted, output is written to the current working
  directory as `<input_stem>-hex.<format>`
- `--hex-size` uses TTRPG-style spacing: center of one hex to center
  of adjacent hexes
- Input must be `.jpg`, `.jpeg`, or `.png`
- Each successful run prints a short report: image dimensions, hex
  size, estimated hexes across/down, line color, and offsets

---

## Tests

```bash
pytest
```

---

## AI Development Disclosure

This project was built using an **Operator-tier AI workflow**:

- **Architecture & Requirements:** Defined by me — I/O design, CLI
  interface, configuration options, grid alignment behavior, and
  output format handling were all human-specified upfront
- **Code Generation:** One-shot generation via
  [Kilocode CLI](https://kilocode.ai) using the GPT o3 Codex agent
  model
- **Debugging & Refactoring:** Primarily handled by the AI agent with
  light manual review and testing by me
- **What this means:** I directed what got built and validated that
  it actually solves the problem. The AI wrote the majority of the
  implementation.

I'm transparent about this because AI-assisted development is part of
how I work. The judgment, the requirements, and the "does this
actually do what I need at the table?" — that's still on me.

---

## Status

![Status](https://img.shields.io/badge/status-works%20for%20me-brightgreen)

> Built primarily for personal use (and my brother's GURPS campaigns).
> Shared in case it saves someone else the same headache. No warranty —
> but it does what it says on the tin.

---

## License

MIT — do what you want with it.

---

## Author

**Brad [Lastname]**
[Your site] · [LinkedIn] · [GitHub]
