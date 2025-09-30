"""Scene 8: 3D Objects & Camera Movement."""

from manim import *
import numpy as np


class ThreeDObjectsScene(ThreeDScene):
    """Scene 8: Show 3D capabilities and camera movement."""

    def construct(self):
        # Set up 3D camera orientation
        self.set_camera_orientation(phi=75 * DEGREES, theta=30 * DEGREES)

        # Create 3D axes
        axes = ThreeDAxes(
            x_range=[-3, 3, 1],
            y_range=[-3, 3, 1],
            z_range=[-3, 3, 1],
            x_length=6,
            y_length=6,
            z_length=6
        )

        self.play(Create(axes), run_time=2)

        # Create 3D shapes positioned around the scene
        sphere = Sphere(radius=0.8, resolution=(20, 20))
        sphere.set_color(BLUE)
        sphere.shift(LEFT * 2 + UP * 1)

        cube = Cube(side_length=1.2)
        cube.set_color(RED)
        cube.shift(RIGHT * 2 + UP * 1)

        cone = Cone(base_radius=0.6, height=1.5)
        cone.set_color(GREEN)
        cone.shift(LEFT * 2 + DOWN * 1.5)

        cylinder = Cylinder(radius=0.5, height=1.5)
        cylinder.set_color(YELLOW)
        cylinder.shift(RIGHT * 2 + DOWN * 1.5)

        # Create shapes one by one
        self.play(Create(sphere), run_time=1.5)
        self.play(Create(cube), run_time=1.5)
        self.play(Create(cone), run_time=1.5)
        self.play(Create(cylinder), run_time=1.5)

        # Rotate individual shapes
        self.play(
            Rotate(sphere, angle=PI, axis=UP),
            Rotate(cube, angle=PI/2, axis=RIGHT),
            run_time=2
        )

        # Begin ambient camera rotation
        self.begin_ambient_camera_rotation(rate=0.3)
        self.wait(4)
        self.stop_ambient_camera_rotation()

        # Show a parametric surface
        surface = Surface(
            lambda u, v: axes.c2p(
                u,
                v,
                0.3 * np.sin(u) * np.cos(v)
            ),
            u_range=[-2, 2],
            v_range=[-2, 2],
            resolution=(20, 20)
        )
        surface.set_color(PURPLE)
        surface.set_opacity(0.7)

        self.play(
            FadeOut(VGroup(sphere, cube, cone, cylinder)),
            run_time=1
        )

        self.play(Create(surface), run_time=2)

        # Camera movement around surface
        self.move_camera(phi=60 * DEGREES, theta=45 * DEGREES, run_time=2)
        self.wait(1)

        # Fade out everything
        self.play(FadeOut(VGroup(axes, surface)), run_time=1)
