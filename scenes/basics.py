"""Scenes 2-3: Basic Shapes & Geometry, Colors & Styling."""

from manim import *

# Rainbow colors for styling demo
RAINBOW_COLORS = [RED, ORANGE, YELLOW, GREEN, BLUE, PURPLE]


class BasicShapesScene(Scene):
    """Scene 2: Showcase fundamental geometric primitives."""

    def construct(self):
        # Create various basic shapes
        circle = Circle(radius=0.8)
        square = Square(side_length=1.5)
        triangle = Triangle()
        rectangle = Rectangle(width=2, height=1)
        pentagon = RegularPolygon(n=5, radius=0.8)
        hexagon = RegularPolygon(n=6, radius=0.8)

        # Group all shapes
        shapes = VGroup(circle, square, triangle, rectangle, pentagon, hexagon)

        # Position them randomly at first
        positions = [
            UP * 1.5 + LEFT * 2,
            UP * 1.5 + RIGHT * 2,
            DOWN * 0.5 + LEFT * 3,
            DOWN * 0.5 + RIGHT * 3,
            DOWN * 2 + LEFT * 1,
            DOWN * 2 + RIGHT * 1
        ]

        for shape, pos in zip(shapes, positions):
            shape.move_to(pos)

        # Create shapes one by one with lag
        self.play(
            AnimationGroup(*[Create(s) for s in shapes], lag_ratio=0.2),
            run_time=4
        )

        # Highlight each shape briefly
        for shape in shapes:
            self.play(Indicate(shape, scale_factor=1.2), run_time=0.3)

        # Arrange into organized grid
        shapes.arrange_in_grid(rows=2, cols=3, buff=1)
        self.play(
            AnimationGroup(*[shape.animate.move_to(shape.get_center()) for shape in shapes]),
            run_time=2
        )

        self.wait(1)

        # Keep shapes for next scene (styling)


class ColorsStylingScene(Scene):
    """Scene 3: Demonstrate color, fill, and stroke capabilities."""

    def construct(self):
        # Create same shapes from previous scene
        circle = Circle(radius=0.8)
        square = Square(side_length=1.5)
        triangle = Triangle()
        rectangle = Rectangle(width=2, height=1)
        pentagon = RegularPolygon(n=5, radius=0.8)
        hexagon = RegularPolygon(n=6, radius=0.8)

        shapes = VGroup(circle, square, triangle, rectangle, pentagon, hexagon)
        shapes.arrange_in_grid(rows=2, cols=3, buff=1)

        # Add shapes
        self.add(shapes)

        # Apply rainbow colors
        self.play(
            *[shape.animate.set_color(color) for shape, color in zip(shapes, RAINBOW_COLORS)],
            run_time=2
        )

        # Vary fill opacity
        self.play(
            *[shape.animate.set_fill(opacity=0.7) for shape in shapes],
            run_time=2
        )

        # Change stroke properties
        self.play(
            *[shape.animate.set_stroke(width=8) for shape in shapes],
            run_time=2
        )

        # Create gradient effect - pulse animation
        self.play(
            *[shape.animate.scale(1.2) for shape in shapes],
            run_time=0.5
        )
        self.play(
            *[shape.animate.scale(1/1.2) for shape in shapes],
            run_time=0.5
        )

        self.wait(1)

        # Fade out for next scene
        self.play(FadeOut(shapes), run_time=1)
