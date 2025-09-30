# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Context

This repository contains comprehensive documentation for Manim (Mathematical Animation engine), a Python library for creating programmatic mathematical animations. The project includes reference documentation and developer guides for working with Manim.

**Key Documentation Files:**
- `MANIM.md` - Comprehensive reference-style documentation covering all aspects of Manim
- `manim-comprehensive-guide.md` - Concise developer-focused guide with practical patterns

## Common Manim Commands

### Rendering
```bash
# Basic rendering with quality levels
manim -ql scene.py SceneName    # Low quality (480p, 15fps)
manim -qm scene.py SceneName    # Medium quality (720p, 30fps)
manim -qh scene.py SceneName    # High quality (1080p, 60fps)

# Preview after rendering
manim -qm -p scene.py SceneName

# Save last frame as image
manim -s scene.py SceneName

# Transparent background
manim -qh --transparent scene.py SceneName

# Interactive development with hot reload
manim scene.py SceneName --prerun --finder -w
```

### Project Setup
```bash
# Initialize new Manim project
manim init project my-project

# Install Manim (using uv)
uv add manim

# macOS dependencies
brew install cairo pkg-config
```

## Core Architecture

Manim is built on three fundamental concepts:

1. **Mobjects (Mathematical Objects)** - Visual elements that can be displayed
   - Base class: `Mobject`
   - Vector graphics: `VMobject`
   - Categories: Geometry, Text, Tables, Graphs, 3D objects

2. **Animations** - Temporal transformations that interpolate mobjects between states
   - Creation: `Create()`, `Write()`, `FadeIn()`
   - Transform: `Transform()`, `ReplacementTransform()`
   - Movement: `Rotate()`, `Scaling()`, `MoveAlongPath()`

3. **Scenes** - Containers that orchestrate mobjects and animations
   - Base class: `Scene`
   - Specialized: `MovingCameraScene`, `ThreeDScene`, `ZoomedScene`

## Scene Structure Pattern

```python
from manim import *

class MyScene(Scene):
    def construct(self):
        # Create mobjects
        circle = Circle()
        text = Text("Hello")

        # Add and animate
        self.play(Create(circle))
        self.play(Write(text))
        self.wait(2)
```

## Development Workflow

### Interactive Development
- Use text editor + Python REPL for hot reloading
- Test code snippets instantly while maintaining state
- Use checkpoints (comments) for state caching

### Common Patterns
- Use `VGroup` for batch operations on multiple objects
- Use `.animate` property for property transformations: `mobject.animate.scale(2)`
- Position objects relatively: `obj.next_to(other, DOWN)`
- Use `MathTex()` with raw strings for LaTeX: `MathTex(r"\frac{1}{2}")`

### Coordinate Systems
- Always use axis coordinates, not raw ones: `axes.c2p(x, y, z)`
- Default position is center unless explicitly moved

### Performance
- Use `VGroup` for fast rendering of multiple objects
- Batch similar animations together
- Set opacity to 0 instead of removing objects when possible

## Key Mobject Types

- **Geometry**: `Circle()`, `Square()`, `Rectangle()`, `Line()`, `Arrow()`, `Polygon()`
- **Text**: `Text()`, `MathTex()`, `Tex()`, `Code()`
- **Math Visualization**: `Axes()`, `Graph()`, `NumberPlane()`
- **3D**: `Sphere()`, `Cube()`, `Cone()`, `Surface()`
- **Grouping**: `VGroup()` for organizing multiple mobjects

## Animation Parameters

All animations accept:
- `run_time` - Duration in seconds
- `rate_func` - Easing function (`linear`, `smooth`, `rush_into`, `rush_from`)
- `lag_ratio` - For staggered animations in groups

## External Resources

- Official docs: https://docs.manim.community/en/stable/
- Community edition (browser): https://try.manim.community/
- Example scenes: https://github.com/3b1b/manim/blob/master/example_scenes.py
- Grant Sanderson's code: https://github.com/3b1b/videos
- you will use uv for this project