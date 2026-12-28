from enum import StrEnum
from pathlib import Path

import manim as m

from themes.themes import apply_theme


class Quality(StrEnum):
    LOW = "low_quality"  # 854x480, 15 fps
    MEDIUM = "medium_quality"  # 1280x720, 30 fps
    HIGH = "high_quality"  # 1920x1080, 60 fps
    PRODUCTION = "production_quality"  # 2560x1440, 60 fps
    FOURK = "fourk_quality"


class Render:
    def __init__(
        self,
        scene_cls: m.Scene,
        filename: str,
        quality=Quality.MEDIUM,
        theme: str = "monokai",
    ):
        apply_theme(theme)

        with m.tempconfig({"quality": Quality(quality), "output_file": filename}):
            self.scene = scene_cls()
            self.scene.render()

    def render_image(self) -> Path:
        path = Path(self.scene.renderer.file_writer.image_file_path)
        if not path.exists():
            path.parent.mkdir(parents=True, exist_ok=True)
        self.scene.renderer.update_frame(self.scene, ignore_skipping=True)
        self.scene.renderer.camera.get_image().save(path)
        return path

    def render_video(self) -> Path:
        return self.scene.renderer.file_writer.movie_file_path


def scale_group_to_frame(*mobjects):
    group = m.VGroup(*mobjects)

    # enlarge the group to minimum of number of times the frame is larger than either width or height
    group.scale(
        min(
            (m.config.frame_width - 0.5) / group.width,
            (m.config.frame_height - 0.5) / group.height,
        )
    ).move_to(m.ORIGIN)

    return group
