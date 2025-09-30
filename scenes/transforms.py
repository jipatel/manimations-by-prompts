"""Scenes 4-5: Transformations and Shape Morphing."""

from manim import *


class TransformationsScene(Scene):
    """Scene 4: Show movement, rotation, and scaling."""

    def construct(self):
        # Create a square at center
        square = Square(side_length=1.5, color=BLUE).set_fill(BLUE, opacity=0.5)
        self.play(Create(square), run_time=1)

        # Move to different positions
        self.play(square.animate.move_to(UP * 2), run_time=1)
        self.play(square.animate.move_to(RIGHT * 3), run_time=1)
        self.play(square.animate.move_to(DOWN * 2), run_time=1)
        self.play(square.animate.move_to(ORIGIN), run_time=1)

        # Demonstrate shift operations
        self.play(square.animate.shift(LEFT * 2), run_time=1)
        self.play(square.animate.shift(RIGHT * 2), run_time=1)

        # Rotate 360 degrees
        self.play(Rotate(square, angle=2*PI), run_time=2)

        # Scale up and down
        self.play(square.animate.scale(2), run_time=1)
        self.play(square.animate.scale(0.5), run_time=1)

        # Combine transformations
        self.play(
            square.animate
            .shift(RIGHT * 3)
            .rotate(PI/4)
            .scale(1.5)
            .set_color(GREEN),
            run_time=2
        )

        self.wait(0.5)

        # Fade out for next scene
        self.play(FadeOut(square), run_time=1)


class ShapeMorphingScene(Scene):
    """Scene 5: Demonstrate transformation between different shapes."""

    def construct(self):
        # Create initial shape
        circle = Circle(radius=1.2, color=RED).set_fill(RED, opacity=0.5)
        self.play(Create(circle), run_time=1)
        self.wait(0.5)

        # Morph through different shapes
        square = Square(side_length=2, color=ORANGE).set_fill(ORANGE, opacity=0.5)
        self.play(Transform(circle, square), run_time=2)
        self.wait(0.5)

        triangle = Triangle(color=YELLOW).scale(1.5).set_fill(YELLOW, opacity=0.5)
        self.play(Transform(circle, triangle), run_time=2)
        self.wait(0.5)

        hexagon = RegularPolygon(n=6, color=GREEN).scale(1.2).set_fill(GREEN, opacity=0.5)
        self.play(Transform(circle, hexagon), run_time=2)
        self.wait(0.5)

        star = Star(n=5, color=BLUE, outer_radius=1.5).set_fill(BLUE, opacity=0.5)
        self.play(Transform(circle, star), run_time=2)
        self.wait(0.5)

        # Return to circle
        final_circle = Circle(radius=1.2, color=PURPLE).set_fill(PURPLE, opacity=0.5)
        self.play(Transform(circle, final_circle), run_time=2)
        self.wait(0.5)

        # Fade out
        self.play(FadeOut(circle), run_time=1)
