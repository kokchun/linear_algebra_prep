import manim as m


def cartesian_coordinates():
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
