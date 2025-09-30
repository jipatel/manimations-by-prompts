"""Scene 11: Complex Composition - Combining Multiple Features."""

from manim import *
import numpy as np


class ComplexCompositionScene(Scene):
    """Scene 11: Combine multiple features into a single impressive visual."""

    def construct(self):
        # Build a complex scene combining multiple elements

        # 1. Create background with geometric shapes
        background_shapes = VGroup(*[
            Circle(radius=0.3).shift(pos).set_opacity(0.2).set_color(color)
            for pos, color in zip(
                [UP*2+LEFT*5, UP*2+RIGHT*5, DOWN*2+LEFT*5, DOWN*2+RIGHT*5],
                [RED, BLUE, GREEN, YELLOW]
            )
        ])

        # 2. Create mathematical formula at the top
        formula = MathTex(
            r"\int_{-\infty}^{\infty} e^{-x^2} dx = \sqrt{\pi}"
        ).to_edge(UP).set_color(YELLOW)

        # 3. Create rotating shapes in the center
        shapes = VGroup(
            Square(side_length=1).set_color(BLUE),
            Circle(radius=0.6).set_color(RED),
            Triangle().scale(0.8).set_color(GREEN)
        ).arrange(RIGHT, buff=1.5)

        # 4. Create a simple graph
        axes = Axes(
            x_range=[-2, 2],
            y_range=[-1, 1],
            x_length=4,
            y_length=2,
            axis_config={"include_tip": False}
        ).scale(0.5).to_edge(DOWN).shift(UP*0.5)

        sine_graph = axes.plot(lambda x: 0.5*np.sin(2*x), color=PURPLE)

        # Animation sequence - build the complex scene
        # Layer 1: Background
        self.play(
            AnimationGroup(
                *[FadeIn(shape) for shape in background_shapes],
                lag_ratio=0.2
            ),
            run_time=2
        )

        # Layer 2: Formula
        self.play(Write(formula), run_time=2)

        # Layer 3: Shapes with staggered creation
        self.play(
            AnimationGroup(
                *[Create(shape) for shape in shapes],
                lag_ratio=0.3
            ),
            run_time=2
        )

        # Layer 4: Graph
        self.play(Create(axes), run_time=1)
        self.play(Create(sine_graph), run_time=1.5)

        # Synchronized animations - everything moves together
        # Rotate shapes
        self.play(
            *[Rotate(shape, angle=PI/2) for shape in shapes],
            background_shapes.animate.set_opacity(0.4),
            formula.animate.set_color(BLUE),
            run_time=2
        )

        # Create orbital motion for shapes
        self.play(
            shapes[0].animate.shift(UP),
            shapes[1].animate.shift(DOWN),
            shapes[2].animate.shift(UP),
            run_time=1
        )

        self.play(
            shapes[0].animate.shift(DOWN),
            shapes[1].animate.shift(UP),
            shapes[2].animate.shift(DOWN),
            run_time=1
        )

        # Finale burst - everything scales and changes color
        all_elements = VGroup(background_shapes, formula, shapes, axes, sine_graph)

        self.play(
            AnimationGroup(
                *[elem.animate.scale(1.1).set_color(PURPLE) for elem in [formula, sine_graph]],
                *[shape.animate.scale(1.2).rotate(PI/4) for shape in shapes],
                background_shapes.animate.set_opacity(0.6),
                lag_ratio=0.1
            ),
            run_time=2
        )

        # Return to normal
        self.play(
            AnimationGroup(
                *[elem.animate.scale(1/1.1) for elem in [formula, sine_graph]],
                *[shape.animate.scale(1/1.2).rotate(-PI/4) for shape in shapes],
                lag_ratio=0.05
            ),
            run_time=1.5
        )

        self.wait(1)

        # Fade out everything smoothly
        self.play(FadeOut(all_elements), run_time=1.5)
