"""Scene 12: Finale & Credits."""

from manim import *


class FinaleScene(Scene):
    """Scene 12: Conclude the showcase with credits."""

    def construct(self):
        # Create main credit text
        main_text = Text("Created with", font_size=48, color=WHITE)
        manim_text = Text("MANIM", font_size=72, weight=BOLD, color=BLUE)
        manim_text.next_to(main_text, DOWN, buff=0.5)

        # Create resource links
        docs_text = Text("docs.manim.community", font_size=32, color=GRAY)
        docs_text.next_to(manim_text, DOWN, buff=1)

        github_text = Text("github.com/ManimCommunity/manim", font_size=28, color=GRAY)
        github_text.next_to(docs_text, DOWN, buff=0.3)

        # Group everything
        credits = VGroup(main_text, manim_text, docs_text, github_text)

        # Decorative elements - small shapes around the credits
        decorations = VGroup(
            Circle(radius=0.2, color=BLUE).shift(UP*2 + LEFT*4),
            Square(side_length=0.3, color=RED).shift(UP*2 + RIGHT*4),
            Triangle().scale(0.2).set_color(GREEN).shift(DOWN*2 + LEFT*4),
            Star(n=5, outer_radius=0.3, color=YELLOW).shift(DOWN*2 + RIGHT*4),
        )

        # Animation sequence
        # Show decorations first
        self.play(
            AnimationGroup(
                *[FadeIn(dec, scale=0.5) for dec in decorations],
                lag_ratio=0.2
            ),
            run_time=1
        )

        # Display "Created with"
        self.play(Write(main_text), run_time=1.5)

        # Display "MANIM" with emphasis
        self.play(
            Write(manim_text),
            run_time=2
        )

        # Pulse effect on MANIM
        self.play(
            manim_text.animate.scale(1.2),
            run_time=0.3
        )
        self.play(
            manim_text.animate.scale(1/1.2),
            run_time=0.3
        )

        # Show resource links
        self.play(
            FadeIn(docs_text),
            FadeIn(github_text),
            run_time=1.5
        )

        # Brief pause to let viewers read
        self.wait(2)

        # Fade to black - everything fades out
        self.play(
            FadeOut(VGroup(credits, decorations)),
            run_time=2
        )

        # Final wait
        self.wait(1)
