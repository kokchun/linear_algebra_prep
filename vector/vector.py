import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium", auto_download=["ipynb"])


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Vectors fundamentals

    In this lecture we'll use numpy for vectors and manim to visualize them
    """)


@app.cell
def _():
    import manim as m
    import marimo as mo

    from themes.themes import apply_theme
    from utils.geometry import Vector2D, cartesian_plane
    from utils.utils import Render, scale_group_to_frame

    theme = mo.ui.dropdown(
        ["latte", "frappe", "macchiato", "mocha", "monokai"],
        value="monokai",
        label="Theme",
    )

    quality = mo.ui.dropdown(
        [q + "_quality" for q in ["low", "medium", "high", "production", "fourk"]],
        label="Quality",
        value="medium_quality",
    )

    theme, quality
    return (
        Render,
        Vector2D,
        apply_theme,
        cartesian_plane,
        m,
        mo,
        quality,
        scale_group_to_frame,
        theme,
    )


@app.cell
def _(apply_theme, theme):
    colors = apply_theme(theme.value)
    print(colors)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Draw two vectors
    """)


@app.cell
def _(Render, Vector2D, cartesian_plane, m, mo, quality, theme):
    import numpy as np

    v1 = np.array([2, 2])
    v2 = np.array([-3, 4])

    plane = cartesian_plane(x_range=(-5, 5), y_range=(-3, 5), x_length=14)
    v = Vector2D(plane)

    class _Vectors(m.Scene):
        vectors = [v.vector((0, 0), end=(x, y)) for x, y in [v1, v2]]

        def construct(self):
            labels = [
                v.label(vec, i, orientation, color=m.WHITE).shift(shift)
                for i, (vec, orientation, shift) in enumerate(
                    zip([v1, v2], [m.UR, m.UL], [m.LEFT * 0.5, m.RIGHT], strict=False),
                    start=1,
                )
            ]

            self.add(plane, *self.vectors, *labels)

    _image = Render(
        _Vectors, quality=quality.value, filename="vectors.png", theme=theme.value
    ).render_image()
    mo.image(_image)
    return np, plane, v, v1, v2


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Animate the vectors
    """)


@app.cell
def _(Render, m, mo, plane, quality, theme, v, v1, v2):
    class _Vectors(m.Scene):
        vectors = [v.vector((0, 0), end=(x, y)) for x, y in [v1, v2]]

        def construct(self):
            labels = [
                v.label(vec, i, orientation, color=m.WHITE).shift(shift)
                for i, (vec, orientation, shift) in enumerate(
                    zip([v1, v2], [m.UR, m.UL], [m.LEFT * 0.5, m.RIGHT], strict=False),
                    start=1,
                )
            ]

            self.play(m.Write(plane))
            self.wait(1)
            self.play(*map(m.GrowArrow, self.vectors))
            self.wait(1)
            self.play(*map(m.Write, labels))

    _video_path = Render(
        _Vectors, quality=quality.value, filename="vector.mp4", theme=theme.value
    ).render_video()

    mo.video(src=_video_path, autoplay=True)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Adding vectors
    """)


@app.cell
def _(
    Render,
    Vector2D,
    cartesian_plane,
    m,
    mo,
    np,
    quality,
    scale_group_to_frame,
    theme,
):
    _v1 = np.array((1, 5))
    _v2 = np.array((2, 3))

    _plane = cartesian_plane(x_range=(-2, 6), y_range=(-1, 6), y_length=4)
    _vector = Vector2D(_plane)
    _vectors = [_vector.vector(end=v) for v in [_v1, _v2]]
    _labels = [
        _vector.label(v, i, color=m.WHITE) for i, v in enumerate([_v1, _v2], start=1)
    ]

    class _VectorAdd(m.Scene):
        def construct(self):
            group = scale_group_to_frame(_plane, *_vectors, *_labels)
            self.add(group)

    _img = Render(
        _VectorAdd, filename="vector_add.png", quality=quality.value, theme=theme.value
    ).render_image()
    mo.image(_img)

    return


@app.cell
def _():
    return


@app.cell
def _(m):
    m.UL


@app.cell
def _(m):
    a = m.MathTex(r"\vec{v}^2")
    isinstance(a, m.Mobject)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Scaling vector
    """)


@app.cell
def _(m):
    type(m.Scene())


@app.cell
def _(m):
    type(m.Arrow()), isinstance(m.Arrow(), m.Mobject)


@app.cell
def _():
    from enum import StrEnum

    class Quality(StrEnum):
        LOW = "low_quality"  # 854x480, 15 fps
        MEDIUM = "medium_quality"  # 1280x720, 30 fps
        HIGH = "high_quality"  # 1920x1080, 60 fps
        PRODUCTION = "production_quality"  # 2560x1440, 60 fps
        FOURK = "fourk_quality"  # 3840x2160, 60 fps

    Quality("low_quality")


@app.cell
def _():
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
