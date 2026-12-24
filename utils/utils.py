from pathlib import Path

import manim as m
import marimo as mo


def cartesian_plane():
    plane = m.NumberPlane(
        x_range=[-7, 7],
        y_range=[-5, 5],
        y_length=7.5,
        axis_config={
            "include_tip": True,
            "tip_width": 0.15,
            "tip_height": 0.15,
        },
        x_axis_config={"color": m.WHITE},
        y_axis_config={"color": m.WHITE},
    )

    return plane


class Render:
    def __init__(self, image_scene: m.Scene, filename: str):
        self.image_scene = image_scene
        self.filename = filename

    def render_image(self) -> Path:
        m.config.output_file = self.filename
        self.image_scene.render()
        path = self.image_scene.renderer.file_writer.image_file_path
        mo.image(path)
