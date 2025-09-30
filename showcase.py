"""Complete Manim Capabilities Showcase - All scenes in one video.

This file contains the complete showcase combining all 12 scenes into a single
seamless video demonstrating Manim's capabilities.

Usage:
    # Low quality preview
    uv run manim -ql showcase.py ManimShowcase

    # High quality final render
    uv run manim -qh showcase.py ManimShowcase
"""

from manim import *
import numpy as np


class ManimShowcase(Scene):
    """Complete Manim capabilities showcase - all scenes in sequence."""

    def show_title(self, title_text):
        """Display a title card for a scene."""
        title = Text(title_text, font_size=56, weight=BOLD, color=BLUE)
        self.play(FadeIn(title, scale=1.2), run_time=0.8)
        self.wait(1)
        self.play(FadeOut(title), run_time=0.5)

    def construct(self):
        """Construct the complete showcase."""

        # =====================================================================
        # SCENE 1: INTRODUCTION (5s)
        # =====================================================================
        self.scene_intro()

        # =====================================================================
        # SCENE 2: BASIC SHAPES (8s)
        # =====================================================================
        self.scene_basic_shapes()

        # =====================================================================
        # SCENE 3: COLORS & STYLING (7s)
        # =====================================================================
        self.scene_colors_styling()

        # =====================================================================
        # SCENE 4: TRANSFORMATIONS (10s)
        # =====================================================================
        self.scene_transformations()

        # =====================================================================
        # SCENE 5: SHAPE MORPHING (10s)
        # =====================================================================
        self.scene_shape_morphing()

        # =====================================================================
        # SCENE 6: TEXT & LATEX (12s)
        # =====================================================================
        self.scene_text_latex()

        # =====================================================================
        # SCENE 7: MATHEMATICAL PLOTTING (12s)
        # =====================================================================
        self.scene_math_plotting()

        # =====================================================================
        # SCENE 8: 3D (will be skipped, needs ThreeDScene)
        # =====================================================================
        # Skipped in unified scene - render separately

        # =====================================================================
        # SCENE 9: DYNAMICS (10s)
        # =====================================================================
        self.scene_dynamics()

        # =====================================================================
        # SCENE 10: DATA VISUALIZATION (10s)
        # =====================================================================
        self.scene_data_viz()

        # =====================================================================
        # SCENE 11: COMPLEX COMPOSITION (12s)
        # =====================================================================
        self.scene_composition()

        # =====================================================================
        # SCENE 12: FINALE (5s)
        # =====================================================================
        self.scene_finale()

    def scene_intro(self):
        """Scene 1: Introduction."""
        # Create subtle background pattern
        background = VGroup(
            Circle(radius=0.5).shift(UP * 2 + LEFT * 3),
            Circle(radius=0.5).shift(UP * 2 + RIGHT * 3),
            Circle(radius=0.5).shift(DOWN * 2 + LEFT * 3),
            Circle(radius=0.5).shift(DOWN * 2 + RIGHT * 3),
            Line(start=UP * 3, end=DOWN * 3).shift(LEFT * 5),
            Line(start=UP * 3, end=DOWN * 3).shift(RIGHT * 5),
        ).set_opacity(0.1).set_color(WHITE)

        # Title and subtitle
        title = Text("MANIM", font_size=96, weight=BOLD, color=BLUE)
        subtitle = Text(
            "Mathematical Animation Engine",
            font_size=36,
            color=WHITE
        )
        subtitle.next_to(title, DOWN, buff=0.5)
        title_group = VGroup(title, subtitle)

        # Animations
        self.play(FadeIn(background), run_time=1)
        self.play(Write(title), run_time=2)
        self.play(FadeIn(subtitle), run_time=1)
        self.wait(1)
        self.play(FadeOut(title_group), FadeOut(background), run_time=1)

    def scene_basic_shapes(self):
        """Scene 2: Basic Shapes."""
        self.show_title("Basic Shapes & Geometry")

        circle = Circle(radius=0.8)
        square = Square(side_length=1.5)
        triangle = Triangle()
        rectangle = Rectangle(width=2, height=1)
        pentagon = RegularPolygon(n=5, radius=0.8)
        hexagon = RegularPolygon(n=6, radius=0.8)

        shapes = VGroup(circle, square, triangle, rectangle, pentagon, hexagon)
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

        self.play(
            AnimationGroup(*[Create(s) for s in shapes], lag_ratio=0.2),
            run_time=4
        )

        for shape in shapes:
            self.play(Indicate(shape, scale_factor=1.2), run_time=0.3)

        shapes.arrange_in_grid(rows=2, cols=3, buff=1)
        self.play(
            AnimationGroup(*[shape.animate.move_to(shape.get_center()) for shape in shapes]),
            run_time=2
        )
        self.wait(1)

        # Clear scene for next scene
        self.play(FadeOut(shapes), run_time=1)

    def scene_colors_styling(self):
        """Scene 3: Colors & Styling."""
        self.show_title("Colors & Styling")

        circle = Circle(radius=0.8)
        square = Square(side_length=1.5)
        triangle = Triangle()
        rectangle = Rectangle(width=2, height=1)
        pentagon = RegularPolygon(n=5, radius=0.8)
        hexagon = RegularPolygon(n=6, radius=0.8)

        shapes = VGroup(circle, square, triangle, rectangle, pentagon, hexagon)
        shapes.arrange_in_grid(rows=2, cols=3, buff=1)

        # Create shapes with animation
        self.play(
            AnimationGroup(*[Create(s) for s in shapes], lag_ratio=0.1),
            run_time=2
        )

        colors = [RED, ORANGE, YELLOW, GREEN, BLUE, PURPLE]
        self.play(
            *[shape.animate.set_color(color) for shape, color in zip(shapes, colors)],
            run_time=2
        )

        self.play(
            *[shape.animate.set_fill(opacity=0.7) for shape in shapes],
            run_time=2
        )

        self.play(
            *[shape.animate.set_stroke(width=8) for shape in shapes],
            run_time=2
        )

        self.play(*[shape.animate.scale(1.2) for shape in shapes], run_time=0.5)
        self.play(*[shape.animate.scale(1/1.2) for shape in shapes], run_time=0.5)

        self.wait(1)
        self.play(FadeOut(shapes), run_time=1)

    def scene_transformations(self):
        """Scene 4: Transformations."""
        self.show_title("Transformations")

        square = Square(side_length=1.5, color=BLUE).set_fill(BLUE, opacity=0.5)
        self.play(Create(square), run_time=1)

        self.play(square.animate.move_to(UP * 2), run_time=1)
        self.play(square.animate.move_to(RIGHT * 3), run_time=1)
        self.play(square.animate.move_to(DOWN * 2), run_time=1)
        self.play(square.animate.move_to(ORIGIN), run_time=1)

        self.play(square.animate.shift(LEFT * 2), run_time=1)
        self.play(square.animate.shift(RIGHT * 2), run_time=1)

        self.play(Rotate(square, angle=2*PI), run_time=2)

        self.play(square.animate.scale(2), run_time=1)
        self.play(square.animate.scale(0.5), run_time=1)

        self.play(
            square.animate.shift(RIGHT * 3).rotate(PI/4).scale(1.5).set_color(GREEN),
            run_time=2
        )
        self.wait(0.5)
        self.play(FadeOut(square), run_time=1)

    def scene_shape_morphing(self):
        """Scene 5: Shape Morphing."""
        self.show_title("Shape Morphing")

        circle = Circle(radius=1.2, color=RED).set_fill(RED, opacity=0.5)
        self.play(Create(circle), run_time=1)
        self.wait(0.5)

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

        final_circle = Circle(radius=1.2, color=PURPLE).set_fill(PURPLE, opacity=0.5)
        self.play(Transform(circle, final_circle), run_time=2)
        self.wait(0.5)

        self.play(FadeOut(circle), run_time=1)

    def scene_text_latex(self):
        """Scene 6: Text & Mathematical Notation."""
        self.show_title("Text & Mathematical Notation")

        text1 = Text("Manim supports text", font_size=48)
        self.play(Write(text1), run_time=2)
        self.wait(1)

        text2 = Text("...and beautiful math!", font_size=48)
        self.play(Transform(text1, text2), run_time=2)
        self.wait(1)
        self.play(FadeOut(text1), run_time=1)

        # Euler's identity (as text)
        euler = Text("e^(iπ) + 1 = 0", font_size=60, color=BLUE)
        self.play(Write(euler), run_time=2)
        self.wait(1.5)
        self.play(FadeOut(euler), run_time=1)

        # Pythagorean theorem (as text)
        pythagoras = Text("a² + b² = c²", font_size=60, color=GREEN)
        self.play(Write(pythagoras), run_time=2)
        self.wait(1.5)
        self.play(FadeOut(pythagoras), run_time=1)

        # Quadratic formula (simplified)
        quadratic = Text("x = (-b ± √(b²-4ac)) / 2a", font_size=50, color=YELLOW)
        self.play(Write(quadratic), run_time=2)
        self.wait(1.5)
        self.play(FadeOut(quadratic), run_time=1)

    def scene_math_plotting(self):
        """Scene 7: Mathematical Plotting."""
        self.show_title("Mathematical Plotting")

        axes = Axes(
            x_range=[-3, 3, 1],
            y_range=[-2, 2, 1],
            x_length=10,
            y_length=6,
            axis_config={"include_tip": True}
        )

        self.play(Create(axes), run_time=2)

        sine = axes.plot(lambda x: np.sin(x), color=BLUE, x_range=[-3, 3])
        sine_label = Text("sin(x)", font_size=24, color=BLUE).next_to(axes.c2p(2.5, np.sin(2.5)), UP)
        self.play(Create(sine), Write(sine_label), run_time=2)
        self.wait(1)

        cosine = axes.plot(lambda x: np.cos(x), color=GREEN, x_range=[-3, 3])
        cosine_label = Text("cos(x)", font_size=24, color=GREEN).next_to(axes.c2p(-2.5, np.cos(-2.5)), DOWN)
        self.play(Create(cosine), Write(cosine_label), run_time=2)
        self.wait(1)

        parabola = axes.plot(lambda x: 0.3 * x**2 - 1, color=YELLOW, x_range=[-3, 3])
        parabola_label = Text("x²", font_size=24, color=YELLOW).next_to(axes.c2p(-1.5, 0.3*(-1.5)**2-1), LEFT)
        self.play(Create(parabola), Write(parabola_label), run_time=2)
        self.wait(1)

        dot = Dot(color=RED)
        dot.move_to(axes.c2p(-3, np.sin(-3)))
        self.play(Create(dot))
        self.play(MoveAlongPath(dot, sine), run_time=2, rate_func=linear)
        self.wait(1)

        self.play(
            FadeOut(VGroup(axes, sine, cosine, parabola,
                          sine_label, cosine_label, parabola_label, dot)),
            run_time=1
        )

    def scene_dynamics(self):
        """Scene 9: Dynamics & Updaters."""
        self.show_title("Updaters & Dynamic Animations")

        tracker = ValueTracker(0)

        circle = Circle(radius=0.5, color=BLUE).set_fill(BLUE, opacity=0)
        circle.move_to(LEFT * 3)

        def circle_updater(mob):
            value = tracker.get_value()
            mob.move_to(LEFT * 3 + RIGHT * value * 6)
            mob.set_fill(opacity=value)

        circle.add_updater(circle_updater)

        label = Text("0.00", font_size=24)
        def label_updater(mob):
            mob.become(Text(f"{tracker.get_value():.2f}", font_size=24))
            mob.next_to(circle, UP)
        label.add_updater(label_updater)

        self.add(circle, label)
        self.play(tracker.animate.set_value(1), run_time=3)
        self.wait(0.5)
        self.play(tracker.animate.set_value(0), run_time=2)

        circle.remove_updater(circle_updater)
        label.clear_updaters()
        self.play(FadeOut(VGroup(circle, label)), run_time=0.5)

        # Path following
        path = Circle(radius=2, color=WHITE).set_stroke(opacity=0.3)
        self.add(path)

        dot = Dot(color=RED, radius=0.15)
        dot.move_to(path.point_from_proportion(0))

        trail = TracedPath(dot.get_center, stroke_color=YELLOW, stroke_width=3)
        self.add(trail, dot)

        self.play(MoveAlongPath(dot, path, rate_func=linear), run_time=3)
        self.wait(0.5)

        # Wave motion
        dots = VGroup(*[
            Dot(color=color, radius=0.12)
            for color in [RED, ORANGE, YELLOW, GREEN, BLUE, PURPLE]
        ])

        for i, d in enumerate(dots):
            d.move_to(LEFT * 3 + UP * (2 - i * 0.8))

        self.play(FadeOut(VGroup(path, dot, trail)), run_time=0.5)
        self.play(FadeIn(dots), run_time=0.5)

        time_tracker = ValueTracker(0)

        def wave_updater(mob, dt):
            t = time_tracker.get_value()
            for i, d in enumerate(mob):
                x = -3
                y = 2 - i * 0.8 + np.sin(t * 2 + i * 0.5) * 0.5
                d.move_to(np.array([x, y, 0]))

        dots.add_updater(wave_updater)
        self.play(time_tracker.animate.set_value(4), run_time=4, rate_func=linear)
        dots.remove_updater(wave_updater)

        self.wait(0.5)
        self.play(FadeOut(dots), run_time=1)

    def scene_data_viz(self):
        """Scene 10: Data Visualization."""
        self.show_title("Data Visualization")

        table = Table(
            [
                ["x", "x²", "x³"],
                ["1", "1", "1"],
                ["2", "4", "8"],
                ["3", "9", "27"]
            ],
            include_outer_lines=True,
            line_config={"stroke_width": 2, "color": BLUE}
        ).scale(0.6).to_edge(UP)

        self.play(Create(table), run_time=3)
        self.wait(1)

        self.play(table.get_rows()[0].animate.set_color(YELLOW), run_time=1)
        self.wait(0.5)

        for i in range(4):
            cell = table.get_entries((i+1, 2))
            self.play(cell.animate.set_color(GREEN), run_time=0.3)

        self.wait(1)
        self.play(table.animate.scale(0.7).to_edge(UP, buff=0.3), run_time=1)

        # Network graph
        vertices = [1, 2, 3, 4, 5]
        edges = [(1, 2), (2, 3), (3, 4), (4, 5), (5, 1), (1, 3), (2, 4)]

        graph = Graph(
            vertices, edges, layout="circular", layout_scale=2,
            vertex_config={"radius": 0.3, "color": BLUE, "fill_opacity": 1},
            edge_config={"stroke_width": 3, "color": WHITE}
        ).shift(DOWN * 1)

        self.play(Create(graph), run_time=3)
        self.wait(1)

        self.play(
            graph.vertices[1].animate.set_color(RED),
            graph.vertices[3].animate.set_color(RED),
            graph.vertices[4].animate.set_color(RED),
            run_time=1
        )

        self.play(
            graph.edges[(1, 3)].animate.set_color(RED).set_stroke(width=6),
            graph.edges[(3, 4)].animate.set_color(RED).set_stroke(width=6),
            run_time=1
        )
        self.wait(1.5)
        self.play(FadeOut(VGroup(table, graph)), run_time=1)

    def scene_composition(self):
        """Scene 11: Complex Composition."""
        self.show_title("Complex Composition")

        background_shapes = VGroup(*[
            Circle(radius=0.3).shift(pos).set_opacity(0.2).set_color(color)
            for pos, color in zip(
                [UP*2+LEFT*5, UP*2+RIGHT*5, DOWN*2+LEFT*5, DOWN*2+RIGHT*5],
                [RED, BLUE, GREEN, YELLOW]
            )
        ])

        formula = Text("∫ e^(-x²) dx = √π", font_size=40, color=YELLOW)
        formula.to_edge(UP)

        shapes = VGroup(
            Square(side_length=1).set_color(BLUE),
            Circle(radius=0.6).set_color(RED),
            Triangle().scale(0.8).set_color(GREEN)
        ).arrange(RIGHT, buff=1.5)

        axes = Axes(
            x_range=[-2, 2], y_range=[-1, 1],
            x_length=4, y_length=2,
            axis_config={"include_tip": False}
        ).scale(0.5).to_edge(DOWN).shift(UP*0.5)

        sine_graph = axes.plot(lambda x: 0.5*np.sin(2*x), color=PURPLE)

        self.play(
            AnimationGroup(*[FadeIn(shape) for shape in background_shapes], lag_ratio=0.2),
            run_time=2
        )
        self.play(Write(formula), run_time=2)
        self.play(
            AnimationGroup(*[Create(shape) for shape in shapes], lag_ratio=0.3),
            run_time=2
        )
        self.play(Create(axes), run_time=1)
        self.play(Create(sine_graph), run_time=1.5)

        self.play(
            *[Rotate(shape, angle=PI/2) for shape in shapes],
            background_shapes.animate.set_opacity(0.4),
            formula.animate.set_color(BLUE),
            run_time=2
        )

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

        self.play(
            AnimationGroup(
                *[elem.animate.scale(1/1.1) for elem in [formula, sine_graph]],
                *[shape.animate.scale(1/1.2).rotate(-PI/4) for shape in shapes],
                lag_ratio=0.05
            ),
            run_time=1.5
        )
        self.wait(1)
        self.play(FadeOut(all_elements), run_time=1.5)

    def scene_finale(self):
        """Scene 12: Finale."""
        # No title for finale - it has its own credits
        main_text = Text("Created with", font_size=48, color=WHITE)
        manim_text = Text("MANIM", font_size=72, weight=BOLD, color=BLUE)
        manim_text.next_to(main_text, DOWN, buff=0.5)

        docs_text = Text("docs.manim.community", font_size=32, color=GRAY)
        docs_text.next_to(manim_text, DOWN, buff=1)

        github_text = Text("github.com/ManimCommunity/manim", font_size=28, color=GRAY)
        github_text.next_to(docs_text, DOWN, buff=0.3)

        credits = VGroup(main_text, manim_text, docs_text, github_text)

        decorations = VGroup(
            Circle(radius=0.2, color=BLUE).shift(UP*2 + LEFT*4),
            Square(side_length=0.3, color=RED).shift(UP*2 + RIGHT*4),
            Triangle().scale(0.2).set_color(GREEN).shift(DOWN*2 + LEFT*4),
            Star(n=5, outer_radius=0.3, color=YELLOW).shift(DOWN*2 + RIGHT*4),
        )

        self.play(
            AnimationGroup(*[FadeIn(dec, scale=0.5) for dec in decorations], lag_ratio=0.2),
            run_time=1
        )
        self.play(Write(main_text), run_time=1.5)
        self.play(Write(manim_text), run_time=2)

        self.play(manim_text.animate.scale(1.2), run_time=0.3)
        self.play(manim_text.animate.scale(1/1.2), run_time=0.3)

        self.play(FadeIn(docs_text), FadeIn(github_text), run_time=1.5)
        self.wait(2)

        self.play(FadeOut(VGroup(credits, decorations)), run_time=2)
        self.wait(1)
