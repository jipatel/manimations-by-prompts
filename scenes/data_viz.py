"""Scene 10: Data Visualization - Tables and Graphs."""

from manim import *


class DataVisualizationScene(Scene):
    """Scene 10: Show tables and graph theory capabilities."""

    def construct(self):
        # Create a data table
        table = Table(
            [
                ["x", "x²", "x³"],
                ["1", "1", "1"],
                ["2", "4", "8"],
                ["3", "9", "27"]
            ],
            include_outer_lines=True,
            line_config={"stroke_width": 2, "color": BLUE}
        ).scale(0.6)

        # Position table
        table.to_edge(UP)

        # Create and fill table
        self.play(Create(table), run_time=3)
        self.wait(1)

        # Highlight specific cells
        # Highlight header row
        self.play(
            table.get_rows()[0].animate.set_color(YELLOW),
            run_time=1
        )
        self.wait(0.5)

        # Highlight x² column
        for i in range(4):
            cell = table.get_entries((i+1, 2))
            self.play(cell.animate.set_color(GREEN), run_time=0.3)

        self.wait(1)

        # Move table up to make room for graph
        self.play(table.animate.scale(0.7).to_edge(UP, buff=0.3), run_time=1)

        # Create network graph
        vertices = [1, 2, 3, 4, 5]
        edges = [
            (1, 2),
            (2, 3),
            (3, 4),
            (4, 5),
            (5, 1),
            (1, 3),
            (2, 4)
        ]

        graph = Graph(
            vertices,
            edges,
            layout="circular",
            layout_scale=2,
            vertex_config={"radius": 0.3, "color": BLUE, "fill_opacity": 1},
            edge_config={"stroke_width": 3, "color": WHITE}
        ).shift(DOWN * 1)

        # Create graph nodes
        self.play(Create(graph.vertices), run_time=2)

        # Create graph edges with lag
        self.play(
            AnimationGroup(
                *[Create(edge) for edge in graph.edges.values()],
                lag_ratio=0.2
            ),
            run_time=2
        )

        self.wait(1)

        # Highlight a path through the graph
        # Color specific vertices
        self.play(
            graph.vertices[1].animate.set_color(RED),
            graph.vertices[3].animate.set_color(RED),
            graph.vertices[5].animate.set_color(RED),
            run_time=1
        )

        # Highlight edges in the path
        self.play(
            graph.edges[(1, 3)].animate.set_color(RED).set_stroke(width=6),
            graph.edges[(3, 5)].animate.set_color(RED).set_stroke(width=6),
            run_time=1
        )

        self.wait(1.5)

        # Fade out everything
        self.play(FadeOut(VGroup(table, graph)), run_time=1)
