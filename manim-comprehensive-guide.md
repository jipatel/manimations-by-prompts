# Comprehensive Manim Guide for Software Developers

See also: `MANIM.md` for an in-depth reference-style companion.

## Overview & Philosophy
Manim is a Python library for mathematical animations. Its philosophy is: **"anything can transform into anything"** — making it powerful for educational visuals.

### Two Versions
- **3Blue1Brown's** version: experimental, less stable
- **Community Edition**: recommended, more stable, browser-based setup at https://try.manim.community/

---

## Core Architecture & Scene Structure
```python
from manim import *
class MyScene(Scene):
    def construct(self):
        # Animation code here
        pass
```
- Scenes inherit from `Scene`
- Animation logic in `construct()`
- Everything is object-oriented (create, animate objects)

### Mobject Hierarchy
- **Mobject**: base class
- **VMobject**: for vector curves, text, shapes
- Objects default to center position unless moved

---

## Animation Workflow
### Object Creation & Addition
```python
circle = Circle()
square = Square()
text = Text("Hello World")
self.add(circle, square, text)
self.play(Write(text))
```

### Animation Methods
- `self.play()` — main method
- `Write()` — text effect
- `Transform()` — morphs one object into another
- Parameters: `run_time`, `rate_func` (easing)

---

## Interactive Development
### Hot Reloading
- Text editor + Python REPL (Sublime + Terminus)
- Test lines instantly, maintain state
- Keyboard shortcut for execution

### Checkpoints
- Use comments for state cache, similar to notebook cells
- For interactive dev use `globals().update(locals())` to fix scope bugs

---

## 3D & Camera Control
### 3D Scenes
```python
axes = ThreeDAxes()
self.add(axes)
```
- Default is XY plane
- Use only where necessary

### Camera Animation
```python
self.play(self.camera.frame.animate.reorient(phi, theta, gamma), runtime=30)
```
- Keyboard shortcut to capture camera state for code

---

## Math Content Handling
### LaTeX Equations
```python
equation = MathTex(r"\frac{dx}{dt} = \sigma(y - x)")
equation.set_color_by_tex("x", RED)
```
- Use `isolate` for variable extraction

---

## Advanced Techniques
### Updaters & Tracking
```python
def update(mobj):
    mobj.move_to(new_pos)
mobject.add_updater(update)
```
- Tracking dots and animated tails

### Animating Groups
```python
group = VGroup()
for i in range(10):
    group.add(obj)
self.play(*[Create(obj) for obj in group])
```

---

## Performance Tips
- Use `VGroup` for fast rendering
- Set opacity to 0, not removal
- Batch similar animations

---

## Integration with External Libraries
### SciPy Example
```python
from scipy.integrate import solve_ivp
def lorenz(t, state): ...
solution = solve_ivp(...)
points = axes.coords_to_points(*solution.y.T)
curve = VMobject().set_points_as_corners(points)
```
- Use ChatGPT for boilerplate and protocol setup

---

## Gotchas & Debugging
- Use axis coordinates not raw ones: `axes.c2p(1,2,0)`
- Scope bugs in interactive mode: `globals().update(locals())` or use explicit params
- Transformations: select correct sub-object/geometry

---

## Professional Workflow
- Suggested file structure:
```
project/
├── scenes/
├── assets/
├── media/
└── utils/
```
- Render via CLI:
    - `manim scene.py SceneName --prerun --finder -w`
- Use Community docs and example scenes: https://github.com/3b1b/manim/blob/master/example_scenes.py
- Grant's code: https://github.com/3b1b/videos

---

## Learning Resources & Next Steps
- Manim Community documentation: https://docs.manim.community/en/stable/
- Community edition docs & testing: https://try.manim.community/
- Example scenes: https://github.com/3b1b/manim/blob/master/example_scenes.py
- All code: https://github.com/3b1b/videos
- Use Sublime (or editor of choice) with Python LSP/autocomplete

---

## Key Takeaways
- Hot reloading is essential for efficient iteration
- Use Community Edition for stability
- Study open-source code for patterns
- Interactive workflow far exceeds pure CLI rendering
- Master coordinate systemality and grouping
