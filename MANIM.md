# Manim Framework Documentation

See also: `manim-comprehensive-guide.md` for a concise, developer-focused overview.

## Table of Contents
- [Overview](#overview)
- [Core Architecture](#core-architecture)
- [Installation and Setup](#installation-and-setup)
- [Configuration System](#configuration-system)
- [Fundamental Building Blocks](#fundamental-building-blocks)
- [Mobjects (Mathematical Objects)](#mobjects-mathematical-objects)
- [Animations](#animations)
- [Scenes](#scenes)
- [Rendering System](#rendering-system)
- [Advanced Features](#advanced-features)
- [Common Patterns and Best Practices](#common-patterns-and-best-practices)
- [Reference Links](#reference-links)

## Overview

Manim (Mathematical Animation engine) is a Python library designed for creating precise, programmatic mathematical animations. Originally created by 3Blue1Brown, the community edition provides extensive capabilities for educational content, mathematical visualizations, and explanatory animations.

**Key Characteristics:**
- Programmatic animation creation using Python
- Focus on mathematical and educational content
- High-quality video output with customizable rendering
- Extensive library of mathematical objects and transformations
- LaTeX integration for mathematical notation

## Core Architecture

Manim is built around three fundamental concepts that work together:

### 1. **Mobjects** (Mathematical Objects)
- The fundamental visual elements that can be displayed
- Represent shapes, text, formulas, graphs, and complex mathematical structures
- Can be styled, positioned, and hierarchically composed

### 2. **Animations**
- Procedures that interpolate mobjects between different states over time
- Control how objects appear, transform, move, and disappear
- Use timing functions and interpolation for smooth transitions

### 3. **Scenes**
- Containers that orchestrate mobjects and animations
- Provide the canvas and timeline for creating videos
- Manage the animation sequence and rendering process

## Installation and Setup

### Basic Installation
```bash
# Using uv (recommended)
uv add manim

# System dependencies (macOS)
brew install cairo pkg-config
```

### Project Structure
```bash
# Create new project
manim init project my-project

# Basic project structure
my-project/
├── main.py          # Scene definitions
├── manim.cfg        # Configuration file
└── media/           # Output directory
```

## Configuration System

Manim offers flexible configuration through multiple methods:

### 1. Command-Line Arguments
```bash
# Basic rendering with medium quality
manim -qm main.py SceneName

# High quality with preview
manim -qh -p main.py SceneName

# Save last frame as image
manim -s main.py SceneName
```

**Common CLI Flags:**
- `-ql`, `-qm`, `-qh`: Low, medium, high quality
- `-p`: Preview after rendering
- `-s`: Save last frame only
- `--transparent`: Transparent background

### 2. Configuration Files (manim.cfg)
```ini
[CLI]
quality = medium_quality
preview = True
output_file = my_animation

[manim]
background_color = WHITE
frame_rate = 30
```

### 3. Programmatic Configuration
```python
from manim import config
config.background_color = WHITE
config.frame_rate = 60
```

**Configuration Precedence (lowest to highest):**
1. Library defaults
2. User-wide config
3. Project config file
4. CLI arguments
5. Programmatic changes

## Fundamental Building Blocks

## Mobjects (Mathematical Objects)

The `Mobject` class is the base class for all visual elements in Manim.

### Core Properties
```python
# Key attributes
mobject.points        # Numpy array of geometric points
mobject.submobjects   # List of child mobjects
mobject.animate       # Special property for animations
```

### Essential Methods
```python
# Positioning and transformation
mobject.move_to(point)
mobject.next_to(other_mobject, direction)
mobject.scale(factor)
mobject.rotate(angle)
mobject.shift(vector)

# Styling
mobject.set_color(color)
mobject.set_fill(color, opacity)
mobject.set_stroke(color, width)

# Hierarchy management
mobject.add(child_mobject)
mobject.remove(child_mobject)
```

### Major Mobject Categories

#### Geometry Module
Located in `manim.mobject.geometry`

**Basic Shapes:**
```python
from manim import *

# Lines and curves
Line(start_point, end_point)
Arrow(start, end)
Circle(radius=1)
Ellipse(width=2, height=1)
Arc(radius=1, angle=PI/2)

# Polygons
Square(side_length=2)
Rectangle(width=4, height=2)
Triangle()
Polygon(*vertices)
RegularPolygon(n=6)  # Hexagon
```

**Advanced Geometric Objects:**
```python
# Sector and annular shapes
Sector(outer_radius=2, inner_radius=1, angle=PI/2)
Annulus(inner_radius=1, outer_radius=2)

# Complex curves
ParametricFunction(lambda t: np.array([t, t**2, 0]), t_range=[-2, 2])
```

#### Text and Mathematical Notation
Located in `manim.mobject.text`

**Text Rendering:**
```python
# Basic text (using Pango)
Text("Hello World", font_size=48)

# LaTeX mathematical notation
MathTex(r"\sum_{n=1}^{\infty} \frac{1}{n^2} = \frac{\pi^2}{6}")
Tex(r"Einstein's formula: $E = mc^2$")

# Numbers with automatic formatting
DecimalNumber(3.14159, num_decimal_places=3)
Integer(42)
```

**Code Display:**
```python
# Syntax-highlighted code
Code(
    code="def fibonacci(n):\n    return n if n <= 1 else fibonacci(n-1) + fibonacci(n-2)",
    language="python",
    font="Consolas"
)
```

#### Tables and Data Visualization
Located in `manim.mobject.table`

```python
# Basic table
Table(
    data=[["A", "B"], ["1", "2"]],
    row_labels=[Text("Row 1"), Text("Row 2")],
    col_labels=[Text("Col 1"), Text("Col 2")]
)

# Mathematical table
MathTable([
    [r"x", r"x^2", r"x^3"],
    ["1", "1", "1"],
    ["2", "4", "8"]
])

# Tables with custom styling
table.add_highlighted_cell((1,1), color=YELLOW)
```

#### Graph Theory Visualization
Located in `manim.mobject.graph`

```python
# Undirected graph
vertices = [1, 2, 3, 4]
edges = [(1, 2), (2, 3), (3, 4), (4, 1)]
graph = Graph(vertices, edges)

# Directed graph
digraph = DiGraph(vertices, edges)

# Custom layouts
graph = Graph(vertices, edges, layout="circular")
```

#### 3D Objects
Located in `manim.mobject.three_d`

```python
# 3D geometric shapes
Sphere(radius=1)
Cube(side_length=2)
Cone(base_radius=1, height=2)
Cylinder(radius=1, height=2)

# 3D surfaces
Surface(
    lambda u, v: np.array([u, v, u**2 + v**2]),
    u_range=[-2, 2],
    v_range=[-2, 2]
)
```

## Animations

The `Animation` class provides the foundation for all temporal transformations.

### Animation Lifecycle
```python
class Animation:
    def begin(self):        # Initialize animation
        pass

    def interpolate(self, alpha):  # Called each frame (alpha: 0->1)
        pass

    def finish(self):       # Cleanup when complete
        pass
```

### Core Animation Types

#### Creation Animations
```python
# Make objects appear
Create(mobject)          # Draw paths/outlines
Write(text_mobject)      # Write text progressively
FadeIn(mobject)          # Fade from transparent
DrawBorderThenFill(shape) # Draw outline then fill
```

#### Transform Animations
```python
# Change object properties
Transform(mobject1, mobject2)           # Morph one into another
ReplacementTransform(mobject1, mobject2) # Replace completely
TransformMatchingParts(group1, group2)   # Smart part matching

# Property changes using .animate
mobject.animate.scale(2)
mobject.animate.rotate(PI/4)
mobject.animate.set_color(BLUE)
mobject.animate.move_to(UP * 2)
```

#### Movement Animations
```python
# Spatial transformations
MoveToTarget(mobject)    # Move to pre-set target
Rotate(mobject, PI/2)    # Rotate around center
Scaling(mobject, 2)      # Scale by factor

# Path following
MoveAlongPath(mobject, path)
```

#### Indication Animations
```python
# Highlight and emphasize
Indicate(mobject)        # Brief highlight
Flash(mobject)           # Quick flash effect
Circumscribe(mobject)    # Draw circle around
ShowIncreasingSubsets(group) # Show parts progressively
```

### Animation Parameters
```python
# Timing control
animation = Create(circle, run_time=3.0)
animation = FadeIn(text, rate_func=ease_in_out)

# Rate functions
rate_func=linear          # Constant speed
rate_func=smooth          # Ease in and out
rate_func=rush_into       # Start slow, end fast
rate_func=rush_from       # Start fast, end slow
```

### Advanced Animation Features

#### Animation Groups
```python
# Simultaneous animations
AnimationGroup(
    FadeIn(obj1),
    FadeIn(obj2),
    lag_ratio=0.5  # Stagger start times
)

# Sequential animations
Succession(
    Create(line),
    Write(text),
    FadeOut(everything)
)
```

#### Custom Animations
```python
class MyAnimation(Animation):
    def interpolate_mobject(self, alpha):
        # Custom transformation logic
        self.mobject.rotate(alpha * PI)
        self.mobject.scale(1 + alpha * 0.5)
```

## Scenes

The `Scene` class orchestrates all mobjects and animations.

### Basic Scene Structure
```python
class MyScene(Scene):
    def construct(self):
        # Scene logic goes here
        circle = Circle()
        self.add(circle)
        self.play(Create(circle))
        self.wait(2)
```

### Essential Scene Methods
```python
# Mobject management
self.add(mobject)           # Add to scene (instantly visible)
self.remove(mobject)        # Remove from scene
self.play(animation)        # Execute animation
self.wait(duration=1)       # Pause animation

# Scene state
self.clear()                # Remove all mobjects
self.add_sound("file.wav")  # Add audio track
```

### Specialized Scene Types

#### Moving Camera Scenes
```python
class MyScene(MovingCameraScene):
    def construct(self):
        # Camera can move and zoom
        self.camera.frame.scale(0.5)  # Zoom in
        self.play(self.camera.frame.animate.move_to(RIGHT * 2))
```

#### 3D Scenes
```python
class My3DScene(ThreeDScene):
    def construct(self):
        # 3D camera controls
        self.set_camera_orientation(phi=75*DEGREES, theta=30*DEGREES)

        cube = Cube()
        self.add(cube)
        self.begin_ambient_camera_rotation(rate=0.1)
```

#### Zoomed Scenes
```python
class MyZoomedScene(ZoomedScene):
    def construct(self):
        # Create zoom window
        self.camera.frame.scale(0.5)
        zoomed_camera = self.zoomed_camera
        zoomed_display = self.zoomed_display
```

## Rendering System

### Internal Architecture

**Rendering Pipeline:**
1. **Scene Initialization** - Create scene instance and configure renderer
2. **Mobject Creation** - Instantiate mathematical objects
3. **Animation Processing** - Execute animations frame by frame
4. **Rasterization** - Convert vector graphics to pixels
5. **Video Encoding** - Combine frames into final video

**Renderer Types:**
- **Cairo Renderer** (default): Vector graphics, high quality
- **OpenGL Renderer**: Real-time rendering, interactive capabilities

### Output Formats
```bash
# Video formats
manim scene.py --format mp4    # Default
manim scene.py --format mov
manim scene.py --format gif

# Image output
manim -s scene.py              # PNG of last frame
manim --format png scene.py    # All frames as images
```

### Quality Settings
```python
# Predefined quality configurations
QUALITIES = {
    "fourk_quality": {
        "pixel_height": 2160,
        "pixel_width": 3840,
        "frame_rate": 60,
    },
    "production_quality": {
        "pixel_height": 1440,
        "pixel_width": 2560,
        "frame_rate": 60,
    },
    "high_quality": {
        "pixel_height": 1080,
        "pixel_width": 1920,
        "frame_rate": 60,
    },
    "medium_quality": {
        "pixel_height": 720,
        "pixel_width": 1280,
        "frame_rate": 30,
    },
    "low_quality": {
        "pixel_height": 480,
        "pixel_width": 854,
        "frame_rate": 15,
    }
}
```

## Advanced Features

### Updater Functions
Create dynamic, responsive animations:

```python
def update_func(mobject, dt):
    # Called every frame
    mobject.rotate(dt)  # Continuous rotation

circle = Circle()
circle.add_updater(update_func)
self.add(circle)
self.wait(5)  # Circle rotates for 5 seconds
```

### ValueTracker for Parameter Animation
```python
tracker = ValueTracker(0)

def update_circle(circle):
    circle.set_fill(opacity=tracker.get_value())

circle = Circle()
circle.add_updater(update_circle)

# Animate the tracked value
self.play(tracker.animate.set_value(1), run_time=3)
```

### Voice-over Integration
```python
# Add narration to animations
with self.voiceover(text="Here we see a circle growing"):
    self.play(Create(circle))
    self.play(circle.animate.scale(2))
```

### Mathematical Function Plotting
```python
# Plot mathematical functions
axes = Axes(x_range=[-3, 3], y_range=[-2, 2])
graph = axes.plot(lambda x: x**2, color=BLUE)
label = axes.get_graph_label(graph, "f(x) = x^2")

self.add(axes, graph, label)
```

### Transformations and Coordinate Systems
```python
# Custom coordinate transformations
def complex_to_R3(z):
    return np.array([z.real, z.imag, 0])

# Apply transformations
mobject.apply_function(lambda p: p + RIGHT)
mobject.apply_matrix([[1, 0], [1, 1]])  # Shear transformation
```

## Common Patterns and Best Practices

### Scene Organization
```python
class IntroScene(Scene):
    def construct(self):
        self.introduce_title()
        self.show_main_concept()
        self.conclude()

    def introduce_title(self):
        title = Text("Mathematical Concepts")
        self.play(Write(title))
        self.wait()
        self.play(FadeOut(title))

    def show_main_concept(self):
        # Main content
        pass

    def conclude(self):
        # Wrap up
        pass
```

### Efficient Animation Sequences
```python
# Group related animations
group = VGroup(circle, square, triangle)
self.play(
    AnimationGroup(*[Create(obj) for obj in group]),
    lag_ratio=0.3
)

# Chain transformations smoothly
self.play(
    circle.animate.scale(2).set_color(BLUE).move_to(UP)
)
```

### Responsive Positioning
```python
# Relative positioning
title = Text("Main Title")
subtitle = Text("Subtitle").next_to(title, DOWN)
diagram = Circle().next_to(subtitle, DOWN, buff=1)

# Alignment
group = VGroup(obj1, obj2, obj3)
group.arrange(RIGHT, buff=0.5)
group.center()
```

### Mathematical Notation Best Practices
```python
# Use raw strings for LaTeX
formula = MathTex(r"\frac{d}{dx}\int_a^x f(t)dt = f(x)")

# Break complex formulas
complex_eq = MathTex(
    r"\sum_{n=1}^{\infty}",
    r"\frac{1}{n^2}",
    r"=",
    r"\frac{\pi^2}{6}"
).arrange(RIGHT)

# Color specific parts
formula[1].set_color(BLUE)  # Highlight fraction
```

### Performance Optimization
```python
# Use VGroup for batch operations
objects = VGroup(*[Circle().shift(i*RIGHT) for i in range(10)])
self.play(Create(objects))  # More efficient than individual Creates

# Minimize unnecessary re-renders
self.add(static_background)  # Add static elements first
# Animate only what changes
```

### Common Animation Patterns

#### Successive Revelation
```python
def reveal_elements(self, elements, delay=0.5):
    for element in elements:
        self.play(FadeIn(element))
        self.wait(delay)
```

#### Morphing Sequences
```python
def morph_sequence(self, shapes):
    current = shapes[0]
    self.add(current)

    for next_shape in shapes[1:]:
        self.play(Transform(current, next_shape))
        self.wait()
```

#### Mathematical Proof Visualization
```python
def show_proof_step(self, equation, highlight_part):
    self.play(Write(equation))
    self.play(Indicate(equation[highlight_part]))
    self.wait(2)
```

## Reference Links

### Official Documentation
- [Main Documentation](https://docs.manim.community/en/stable/)
- [Tutorials & Guides](https://docs.manim.community/en/stable/tutorials_guides.html)
- [Complete Reference](https://docs.manim.community/en/stable/reference.html)

### Key Reference Pages
- [Mobject Base Class](https://docs.manim.community/en/stable/reference/manim.mobject.mobject.Mobject.html)
- [Scene Base Class](https://docs.manim.community/en/stable/reference/manim.scene.scene.Scene.html)
- [Animation Base Class](https://docs.manim.community/en/stable/reference/manim.animation.animation.Animation.html)
- [Configuration Guide](https://docs.manim.community/en/stable/guides/configuration.html)
- [Deep Dive into Internals](https://docs.manim.community/en/stable/guides/deep_dive.html)

### Module References
- [Geometry Module](https://docs.manim.community/en/stable/reference/manim.mobject.geometry.html)
- [Text Module](https://docs.manim.community/en/stable/reference/manim.mobject.text.html)
- [Table Module](https://docs.manim.community/en/stable/reference/manim.mobject.table.html)
- [Graph Module](https://docs.manim.community/en/stable/reference/manim.mobject.graph.html)

### Community Resources
- [GitHub Repository](https://github.com/ManimCommunity/manim)
- [Discord Community](https://discord.gg/manimcommunity)
- [Example Gallery](https://docs.manim.community/en/stable/examples.html)

---

*This documentation represents a comprehensive understanding of the Manim framework based on official documentation study as of September 2024.*