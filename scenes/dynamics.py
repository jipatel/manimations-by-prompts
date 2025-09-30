"""Scene 9: Updaters & Dynamic Animations."""

from manim import *
import numpy as np


class DynamicsScene(Scene):
    """Scene 9: Demonstrate dynamic, reactive animations with updaters."""

    def construct(self):
        # Create a ValueTracker
        tracker = ValueTracker(0)

        # Create a circle that responds to the tracker
        circle = Circle(radius=0.5, color=BLUE).set_fill(BLUE, opacity=0)
        circle.move_to(LEFT * 3)

        # Add updater to the circle
        def circle_updater(mob):
            value = tracker.get_value()
            mob.move_to(LEFT * 3 + RIGHT * value * 6)
            mob.set_fill(opacity=value)

        circle.add_updater(circle_updater)

        # Label showing the value
        label = DecimalNumber(0, num_decimal_places=2)
        label.add_updater(lambda m: m.set_value(tracker.get_value()))
        label.add_updater(lambda m: m.next_to(circle, UP))

        # Add objects
        self.add(circle, label)

        # Animate the tracker
        self.play(tracker.animate.set_value(1), run_time=3)
        self.wait(0.5)

        # Animate back
        self.play(tracker.animate.set_value(0), run_time=2)

        # Remove updaters
        circle.remove_updater(circle_updater)
        label.clear_updaters()

        self.play(FadeOut(VGroup(circle, label)), run_time=0.5)

        # Demonstrate path following
        # Create a circular path
        path = Circle(radius=2, color=WHITE).set_stroke(opacity=0.3)
        self.add(path)

        # Create a dot that follows the path
        dot = Dot(color=RED, radius=0.15)
        dot.move_to(path.point_from_proportion(0))

        # Create trail effect using updater
        trail = TracedPath(dot.get_center, stroke_color=YELLOW, stroke_width=3)
        self.add(trail, dot)

        # Animate dot moving along the path
        self.play(
            MoveAlongPath(dot, path, rate_func=linear),
            run_time=3
        )

        self.wait(0.5)

        # Create multiple dots with synchronized movement
        dots = VGroup(*[
            Dot(color=color, radius=0.12)
            for color in [RED, ORANGE, YELLOW, GREEN, BLUE, PURPLE]
        ])

        # Position dots in a line
        for i, dot in enumerate(dots):
            dot.move_to(LEFT * 3 + UP * (2 - i * 0.8))

        self.play(FadeOut(VGroup(path, dot, trail)), run_time=0.5)
        self.play(FadeIn(dots), run_time=0.5)

        # Create wave motion using updaters
        time_tracker = ValueTracker(0)

        def wave_updater(mob, dt):
            t = time_tracker.get_value()
            for i, dot in enumerate(mob):
                x = -3
                y = 2 - i * 0.8 + np.sin(t * 2 + i * 0.5) * 0.5
                dot.move_to(np.array([x, y, 0]))

        dots.add_updater(wave_updater)

        # Animate the wave
        self.play(time_tracker.animate.set_value(4), run_time=4, rate_func=linear)

        dots.remove_updater(wave_updater)

        self.wait(0.5)

        # Fade out
        self.play(FadeOut(dots), run_time=1)
