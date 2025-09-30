"""Main entry point for the Manim Capabilities Showcase.

This module combines all individual scenes into a single comprehensive showcase.

Usage:
    # Render individual scenes
    manim -ql main.py IntroScene
    manim -qm main.py BasicShapesScene

    # Render complete showcase (note: 3D scene must be rendered separately)
    manim -qh main.py ManimShowcase

    # Preview while developing
    manim -ql -p main.py ManimShowcase
"""

from manim import *

# Import all scenes
from scenes.intro import IntroScene
from scenes.basics import BasicShapesScene, ColorsStylingScene
from scenes.transforms import TransformationsScene, ShapeMorphingScene
from scenes.math import TextLatexScene, MathPlottingScene
from scenes.three_d import ThreeDObjectsScene
from scenes.dynamics import DynamicsScene
from scenes.data_viz import DataVisualizationScene
from scenes.composition import ComplexCompositionScene
from scenes.finale import FinaleScene


# Individual scene exports for easy rendering
__all__ = [
    "IntroScene",
    "BasicShapesScene",
    "ColorsStylingScene",
    "TransformationsScene",
    "ShapeMorphingScene",
    "TextLatexScene",
    "MathPlottingScene",
    "ThreeDObjectsScene",
    "DynamicsScene",
    "DataVisualizationScene",
    "ComplexCompositionScene",
    "FinaleScene",
]
