# Manim Capabilities Showcase

A comprehensive demonstration of [Manim Community](https://www.manim.community/) features, showcasing mathematical animations from basic shapes to complex compositions.

## Overview

This project creates a ~2-minute video demonstrating Manim's core capabilities across 11 distinct scenes:

1. **Introduction** - Title and branding
2. **Basic Shapes & Geometry** - Geometric primitives
3. **Colors & Styling** - Visual transformations
4. **Transformations** - Movement, rotation, scaling
5. **Shape Morphing** - Smooth shape transitions
6. **Text & Mathematical Notation** - Text rendering and formulas
7. **Mathematical Plotting** - Function graphs and plotting
8. **Updaters & Dynamic Animations** - Reactive animations
9. **Data Visualization** - Tables and network graphs
10. **Complex Composition** - Combined features
11. **Finale** - Credits

## Prerequisites

- **Python 3.8+** (Python 3.11 recommended)
- **macOS** (the project uses `uv` which works best on macOS/Linux)
- **Homebrew** (for installing system dependencies)

## Installation

### 1. Install System Dependencies

On macOS, install Cairo and pkg-config:

```bash
brew install cairo pkg-config
```

### 2. Install uv (Python Package Manager)

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Or with Homebrew:

```bash
brew install uv
```

### 3. Clone and Setup Project

```bash
# Clone the repository
git clone <repository-url>
cd manimations-by-prompts

# Install dependencies (uv will create a virtual environment automatically)
uv sync
```

If `uv sync` doesn't work, you can manually install:

```bash
uv add manim
```

## Usage

### Render the Complete Showcase

**Low Quality (for testing):**
```bash
uv run manim -ql showcase.py ManimShowcase
```

**Medium Quality (720p, 30fps):**
```bash
uv run manim -qm showcase.py ManimShowcase
```

**High Quality (1080p, 60fps):**
```bash
uv run manim -qh showcase.py ManimShowcase
```

**Preview after rendering:**
```bash
uv run manim -qh -p showcase.py ManimShowcase
```

### Render Individual Scenes

You can render individual scenes for testing or development:

```bash
# Introduction scene
uv run manim -ql scenes/intro.py IntroScene

# Basic shapes
uv run manim -ql scenes/basics.py BasicShapesScene

# Transformations
uv run manim -ql scenes/transforms.py TransformationsScene

# 3D scene (separate from main showcase)
uv run manim -ql scenes/three_d.py ThreeDObjectsScene

# And so on...
```

### Output Location

Rendered videos are saved in:
```
media/videos/showcase/<quality>/ManimShowcase.mp4
```

Where `<quality>` is one of:
- `480p15/` - Low quality
- `720p30/` - Medium quality
- `1080p60/` - High quality

## Project Structure

```
manimations-by-prompts/
├── showcase.py              # Complete showcase (all scenes combined)
├── main.py                  # Individual scene exports
├── scenes/                  # Individual scene modules
│   ├── intro.py            # Scene 1: Introduction
│   ├── basics.py           # Scenes 2-3: Shapes & styling
│   ├── transforms.py       # Scenes 4-5: Transformations
│   ├── math.py             # Scenes 6-7: Text & plotting
│   ├── three_d.py          # Scene 8: 3D objects (separate)
│   ├── dynamics.py         # Scene 9: Updaters
│   ├── data_viz.py         # Scene 10: Data visualization
│   ├── composition.py      # Scene 11: Complex composition
│   └── finale.py           # Scene 12: Credits
├── utils/                   # Helper utilities
│   ├── colors.py           # Color palette constants
│   └── helpers.py          # Reusable functions
├── manim.cfg               # Manim configuration
├── DESIGN.md               # Detailed design document
├── CLAUDE.md               # Claude Code guidance
└── media/                  # Output directory (git-ignored)
```

## Configuration

The project uses `manim.cfg` for default settings:

```ini
[CLI]
quality = high_quality
preview = False

[manim]
background_color = #0E1117
frame_rate = 60
pixel_height = 1080
pixel_width = 1920
```

You can override these settings with command-line flags.

## Development

### Quality Flags

- `-ql` - Low quality (480p, 15fps) - fast rendering for testing
- `-qm` - Medium quality (720p, 30fps) - balanced
- `-qh` - High quality (1080p, 60fps) - final output
- `-qk` - 4K quality (2160p, 60fps) - maximum quality

### Other Useful Flags

- `-p` - Preview video after rendering
- `-s` - Save last frame as image
- `--transparent` - Transparent background
- `-a` - Render all scenes in file

### Hot Reloading

For development, you can use the `-ql` flag for quick iterations:

```bash
uv run manim -ql -p showcase.py ManimShowcase
```

## Notes

### LaTeX Support

This project uses plain text for mathematical formulas instead of LaTeX. If you want proper LaTeX rendering:

1. Install BasicTeX:
   ```bash
   brew install --cask basictex
   ```

2. Restart your terminal or run:
   ```bash
   eval "$(/usr/libexec/path_helper)"
   ```

3. Modify the scenes to use `MathTex()` instead of `Text()` for formulas.

### 3D Scenes

The 3D scene (`ThreeDObjectsScene`) is not included in the main showcase because it requires `ThreeDScene` instead of `Scene`. Render it separately:

```bash
uv run manim -qh scenes/three_d.py ThreeDObjectsScene
```

## Resources

- **Manim Documentation:** https://docs.manim.community/
- **Manim Community:** https://www.manim.community/
- **Example Gallery:** https://docs.manim.community/en/stable/examples.html
- **GitHub:** https://github.com/ManimCommunity/manim

## Troubleshooting

### "No module named 'manim'"

Make sure you're using `uv run` to execute commands:
```bash
uv run manim -ql showcase.py ManimShowcase
```

### "cairo" errors

Install Cairo system dependencies:
```bash
brew install cairo pkg-config
```

### Slow rendering

Use lower quality for testing:
```bash
uv run manim -ql showcase.py ManimShowcase
```

### Permission errors

Make sure the `media/` directory is writable:
```bash
chmod -R 755 media/
```

## License

This project is provided as-is for educational and demonstration purposes.

## Credits

Created with [Manim Community](https://www.manim.community/) - A community-maintained Python library for creating mathematical animations.
