"""Scene 1: Introduction and Title."""

from manim import *


class IntroScene(Scene):
    """Introduction scene with title and subtitle."""

    def construct(self):
        # Create subtle background pattern
        background = VGroup(
            Circle(radius=0.5).shift(UP * 2 + LEFT * 3),
            Circle(radius=0.5).shift(UP * 2 + RIGHT * 3),
            Circle(radius=0.5).shift(DOWN * 2 + LEFT * 3),
            Circle(radius=0.5).shift(DOWN * 2 + RIGHT * 3),
            Line(start=UP * 3, end=DOWN * 3).shift(LEFT * 5),
            Line(start=UP * 3, end=DOWN * 3).shift(RIGHT * 5),
        ).set_opacity(0.1).set_color(WHITE)
        self.add(background)

        # Title and subtitle
        title = Text("MANIM", font_size=96, weight=BOLD, color=BLUE)
        subtitle = Text(
            "Mathematical Animation Engine",
            font_size=36,
            color=WHITE
        )
        subtitle.next_to(title, DOWN, buff=0.5)

        # Group for easier manipulation
        title_group = VGroup(title, subtitle)

        # Animation sequence
        # 1. Fade in background (already added)
        self.play(FadeIn(background), run_time=1)

        # 2. Write title with dramatic effect
        self.play(Write(title), run_time=2)

        # 3. Fade in subtitle
        self.play(FadeIn(subtitle), run_time=1)

        # 4. Brief pause
        self.wait(1)

        # 5. Fade out everything for next scene
        self.play(FadeOut(title_group), FadeOut(background), run_time=1)
