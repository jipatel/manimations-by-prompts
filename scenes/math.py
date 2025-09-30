"""Scenes 6-7: Text & LaTeX, Mathematical Plotting."""

from manim import *
import numpy as np


class TextLatexScene(Scene):
    """Scene 6: Showcase text rendering and mathematical notation."""

    def construct(self):
        # Plain text
        text1 = Text("Manim supports text", font_size=48)
        self.play(Write(text1), run_time=2)
        self.wait(1)

        # Transform to different text
        text2 = Text("...and beautiful math!", font_size=48)
        self.play(Transform(text1, text2), run_time=2)
        self.wait(1)

        # Clear text
        self.play(FadeOut(text1), run_time=1)

        # Display famous formulas
        # Euler's identity
        euler = MathTex(
            r"e^{i\pi}", r"+", r"1", r"=", r"0"
        ).scale(1.2)
        euler[0].set_color(BLUE)   # e^(iπ)
        euler[2].set_color(GREEN)  # 1
        euler[4].set_color(RED)    # 0

        self.play(Write(euler), run_time=2)
        self.wait(1.5)
        self.play(FadeOut(euler), run_time=1)

        # Pythagorean theorem
        pythagoras = MathTex(
            r"a^2", r"+", r"b^2", r"=", r"c^2"
        ).scale(1.2)
        pythagoras[0].set_color(BLUE)
        pythagoras[2].set_color(GREEN)
        pythagoras[4].set_color(RED)

        self.play(Write(pythagoras), run_time=2)
        self.wait(1.5)
        self.play(FadeOut(pythagoras), run_time=1)

        # Quadratic formula
        quadratic = MathTex(
            r"x = \frac{-b \pm \sqrt{b^2-4ac}}{2a}"
        ).scale(1.2)
        quadratic.set_color(YELLOW)

        self.play(Write(quadratic), run_time=2)
        self.wait(1.5)

        # Fade out
        self.play(FadeOut(quadratic), run_time=1)


class MathPlottingScene(Scene):
    """Scene 7: Demonstrate function plotting and graph capabilities."""

    def construct(self):
        # Create axes
        axes = Axes(
            x_range=[-3, 3, 1],
            y_range=[-2, 2, 1],
            x_length=10,
            y_length=6,
            axis_config={"include_tip": True, "include_numbers": True}
        )
        axes_labels = axes.get_axis_labels(x_label="x", y_label="y")

        self.play(Create(axes), Write(axes_labels), run_time=2)

        # Plot sine wave
        sine = axes.plot(lambda x: np.sin(x), color=BLUE, x_range=[-3, 3])
        sine_label = axes.get_graph_label(sine, r"\sin(x)", x_val=2.5, direction=UP)

        self.play(Create(sine), Write(sine_label), run_time=2)
        self.wait(1)

        # Plot cosine wave
        cosine = axes.plot(lambda x: np.cos(x), color=GREEN, x_range=[-3, 3])
        cosine_label = axes.get_graph_label(cosine, r"\cos(x)", x_val=-2.5, direction=DOWN)

        self.play(Create(cosine), Write(cosine_label), run_time=2)
        self.wait(1)

        # Plot parabola
        parabola = axes.plot(lambda x: 0.3 * x**2 - 1, color=YELLOW, x_range=[-3, 3])
        parabola_label = axes.get_graph_label(parabola, r"x^2", x_val=-1.5, direction=LEFT)

        self.play(Create(parabola), Write(parabola_label), run_time=2)
        self.wait(1)

        # Animate dot moving along sine curve
        dot = Dot(color=RED)
        dot.move_to(axes.c2p(-3, np.sin(-3)))

        self.play(Create(dot))

        # Move dot along sine wave
        self.play(
            MoveAlongPath(dot, sine),
            run_time=2,
            rate_func=linear
        )

        self.wait(1)

        # Fade out everything
        self.play(
            FadeOut(VGroup(axes, axes_labels, sine, cosine, parabola,
                          sine_label, cosine_label, parabola_label, dot)),
            run_time=1
        )
