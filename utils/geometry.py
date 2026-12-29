import manim as m


def cartesian_plane(x_range=(-7, 7), y_range=(-5, 5), **kwargs):
    plane = m.NumberPlane(
        x_range=x_range,
        y_range=y_range,
        axis_config={
            "include_tip": True,
            "tip_width": 0.15,
            "tip_height": 0.15,
            "include_ticks": True,
            "tick_size": 0.04,
            "decimal_number_config": {"color": m.GREY, "num_decimal_places": 0},
            "tip_shape": m.StealthTip,
        },
        x_axis_config={"color": m.GRAY_C},
        y_axis_config={"color": m.GRAY_C},
        **kwargs,
    )

    for axis, direction in ((plane.x_axis, m.DOWN), (plane.y_axis, m.LEFT)):
        axis.add_numbers(
            direction=direction, buff=m.MED_SMALL_BUFF, font_size=18, excluding=[0]
        )

    return plane


class Vector2D:
    def __init__(self, plane):
        self.plane = plane

    def vector(self, start=(0, 0), end=(1, 1), **kwargs) -> m.Mobject:
        return m.Arrow(
            start=self.plane.c2p(start),
            end=self.plane.c2p(end),
            buff=0,
            stroke_width=3,
            tip_length=0.15,
        )

    def label(self, value, i=None, orientation=m.UR, **kwargs) -> m.Mobject:
        vector = self.vector((0, 0), end=value)
        index_str = rf"_{{{i}}}" if i else ""
        return m.MathTex(
            rf"\vec{{v}}{index_str} = ({value[0]}, {value[1]})", font_size=24, **kwargs
        ).next_to(vector.get_end(), orientation, buff=m.SMALL_BUFF)
