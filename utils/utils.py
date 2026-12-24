from pathlib import Path

import manim as m


class Render:
    def __init__(
        self,
        scene: m.Scene,
    ):
        self.scene = scene
        self.scene.render()

    def render_image(self) -> Path:
        return self.scene.renderer.file_writer.image_file_path

    def render_video(self) -> Path:
        return self.scene.renderer.file_writer.movie_file_path
