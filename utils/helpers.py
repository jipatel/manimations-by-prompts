"""Helper functions for common animation patterns."""

from manim import *


def create_background_pattern(opacity=0.1):
    """Create a subtle geometric background pattern.

    Args:
        opacity: Opacity of the background elements

    Returns:
        VGroup containing background elements
    """
    background = VGroup(
        Circle(radius=0.5).shift(UP * 2 + LEFT * 3),
        Circle(radius=0.5).shift(UP * 2 + RIGHT * 3),
        Circle(radius=0.5).shift(DOWN * 2 + LEFT * 3),
        Circle(radius=0.5).shift(DOWN * 2 + RIGHT * 3),
        Line(start=UP * 3, end=DOWN * 3).shift(LEFT * 5),
        Line(start=UP * 3, end=DOWN * 3).shift(RIGHT * 5),
    )
    background.set_opacity(opacity).set_color(WHITE)
    return background


def create_with_lag(scene, objects, lag_ratio=0.2, run_time=2):
    """Create multiple objects with a lag between each.

    Args:
        scene: The Scene instance
        objects: List of mobjects to create
        lag_ratio: Time lag between animations (0-1)
        run_time: Total runtime for all animations
    """
    scene.play(
        AnimationGroup(*[Create(obj) for obj in objects], lag_ratio=lag_ratio),
        run_time=run_time
    )


def write_with_lag(scene, objects, lag_ratio=0.3, run_time=2):
    """Write multiple text objects with a lag between each.

    Args:
        scene: The Scene instance
        objects: List of text mobjects to write
        lag_ratio: Time lag between animations (0-1)
        run_time: Total runtime for all animations
    """
    scene.play(
        AnimationGroup(*[Write(obj) for obj in objects], lag_ratio=lag_ratio),
        run_time=run_time
    )


def color_gradient(objects, start_color=BLUE, end_color=PURPLE):
    """Apply a color gradient to a list of objects.

    Args:
        objects: List of mobjects
        start_color: Starting color
        end_color: Ending color

    Returns:
        List of animations setting colors
    """
    n = len(objects)
    return [
        obj.animate.set_color(
            interpolate_color(start_color, end_color, i / (n - 1) if n > 1 else 0)
        )
        for i, obj in enumerate(objects)
    ]
