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
    return (colors,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Draw two vectors
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Animate the vectors
    """)


@app.cell
def _(Render, Vector2D, cartesian_plane, m, mo, quality, theme):
    import numpy as np

    _v1 = np.array([2, 2])
    _v2 = np.array([-3, 4])

    _plane = cartesian_plane(x_range=(-5, 5), y_range=(-3, 5), x_length=14)
    _v = Vector2D(_plane)

    class _Vectors(m.Scene):
        vectors = [_v.vector((0, 0), end=(x, y)) for x, y in [_v1, _v2]]

        def construct(self):
            labels = [
                _v.label(vec, i, orientation, color=m.WHITE).shift(shift)
                for i, (vec, orientation, shift) in enumerate(
                    zip(
                        [_v1, _v2], [m.UR, m.UL], [m.LEFT * 0.5, m.RIGHT], strict=False
                    ),
                    start=1,
                )
            ]

            self.play(m.Write(_plane))
            self.wait(1)
            self.play(*map(m.GrowArrow, self.vectors))
            self.wait(1)
            self.play(*map(m.Write, labels))

    _render = Render(
        _Vectors, filename="vectors", quality=quality.value, theme=theme.value
    )

    _img, _video = _render.render_image(), _render.render_video()

    mo.vstack([mo.image(_img), mo.video(_video)])
    return (np,)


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
    colors,
    m,
    mo,
    np,
    quality,
    scale_group_to_frame,
    theme,
):
    _v1 = np.array((2, 1))
    _v2 = np.array((1, 3))
    _v3 = _v1 + _v2

    _plane = cartesian_plane(x_range=(-1, 6), y_range=(-2, 5), y_length=4)
    _vector = Vector2D(_plane)
    _vectors = [_vector.vector(end=v) for v in [_v1, _v2, _v3]]

    # resultant
    _vectors[-1].color = colors["yellow"]
    _label_v3 = (
        m.MathTex(
            rf"\vec{{v}}_3 = ({_v3[0]}, {_v3[1]})", font_size=24, color=colors["text"]
        )
        .next_to(
            _vectors[-1],
            m.UR,
            buff=0,
        )
        .scale(0.7)
        .shift(m.LEFT * 0.5)
    )

    _labels = [
        _vector.label(v, i, color=m.WHITE).shift(m.LEFT * 0.5).scale(0.7)
        for i, v in enumerate([_v1, _v2], start=1)
    ]

    _sides = [
        m.DashedLine(_plane.c2p(*v), _plane.c2p(*_v3), color=colors["overlay"])
        for v in (_v1, _v2)
    ]

    class _VectorAdd(m.Scene):
        def construct(self):
            scale_group_to_frame(_plane, *_vectors, *_labels, _label_v3, *_sides)
            self.play(m.Write(_plane))
            self.wait(1)
            self.play(*map(m.GrowArrow, _vectors[:-1]))
            self.wait(1)
            self.play(*map(m.Write, _labels))
            self.wait(1)
            self.play(*map(m.Create, _sides), run_time=1.5, rate_func=m.linear)
            self.wait(1)
            self.play(m.GrowArrow(_vectors[-1]))
            self.wait(1)
            self.play(map(m.Write, _label_v3))

    _render = Render(
        _VectorAdd, filename="vector_add", quality=quality.value, theme=theme.value
    )

    _img, _video = _render.render_image(), _render.render_video()

    mo.vstack([mo.image(_img), mo.video(_video)])


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Vector subtraction
    """)


@app.cell
def _(
    Render,
    Vector2D,
    cartesian_plane,
    colors,
    m,
    mo,
    np,
    quality,
    scale_group_to_frame,
    theme,
):
    _v1 = np.array((2, 1))
    _v2 = np.array((1, 3))
    _v3 = _v1 - _v2

    _plane = cartesian_plane(x_range=(-2, 4), y_range=(-1, 5), y_length=4)
    _vector = Vector2D(_plane)
    _vectors = [_vector.vector(end=v) for v in [_v1, _v2]]

    # resultant vector
    _vectors.append(_vector.vector(start=_v2, end=_v1).set_color(colors["yellow"]))

    _label_v3 = (
        m.MathTex(r"\vec{v}_3 = \vec{v}_1-\vec{v}_2", font_size=24, color=m.WHITE)
        .move_to(_vectors[-1])
        .shift(m.RIGHT * 0.6)
        .scale(0.7)
    )

    _labels = [
        _vector.label(v, i, color=m.WHITE).shift(m.LEFT * 0.5).scale(0.7)
        for i, v in enumerate([_v1, _v2], start=1)
    ]

    _labels[0].shift(m.DOWN * 0.5)

    class _VectorSub(m.Scene):
        def construct(self):
            scale_group_to_frame(_plane, *_vectors, *_labels, _label_v3)
            self.play(m.Write(_plane))
            self.wait(1)
            self.play(*map(m.GrowArrow, _vectors[:-1]))
            self.wait(1)
            self.play(*map(m.Write, _labels))
            self.wait(1)
            self.play(m.GrowArrow(_vectors[-1]))
            self.wait(1)
            self.play(m.Write(_label_v3))

    _render = Render(
        _VectorSub, filename="vector_sub", quality=quality.value, theme=theme.value
    )

    _img, _video = _render.render_image(), _render.render_video()

    mo.vstack([mo.image(_img), mo.video(_video)])


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Scale vector

    LLM generated code
    """)


@app.cell
def _(
    Render,
    cartesian_plane,
    colors,
    m,
    mo,
    quality,
    scale_group_to_frame,
    theme,
):
    _plane = cartesian_plane(x_range=(-5, 5), y_range=(-5, 5), y_length=4)

    class _ScaleVector(m.Scene):
        def construct(self):
            plane = _plane.copy()
            scale_group_to_frame(plane)
            plane.to_edge(m.RIGHT)  # keep the text off the grid
            k = m.ValueTracker(1)
            text_color = colors["text"]

            def make_arrow(value, color):
                value = value if abs(value) > 0.001 else 0.001
                return m.Arrow(
                    plane.c2p(0, 0),
                    plane.c2p(value, value),
                    buff=0,
                    stroke_width=3,
                    tip_length=0.15,
                    color=color,
                )

            original = make_arrow(1, colors["red"])
            scaled = m.always_redraw(lambda: make_arrow(k.get_value(), m.YELLOW))

            def number(value, color):
                return m.DecimalNumber(
                    value, num_decimal_places=2, font_size=32, color=color
                )

            def row(*items):
                mobs = [
                    m.Text(i, font_size=22, color=text_color)
                    if isinstance(i, str)
                    else i
                    for i in items
                ]
                return m.VGroup(*mobs).arrange(m.RIGHT, buff=0.12)

            def make_readout():
                x = k.get_value()
                return (
                    m.VGroup(
                        row("v = (1, 1)").set_color(colors["red"]),
                        row("scale α =", number(x, text_color)),
                        row(
                            "αv = (", number(x, m.YELLOW), ",", number(x, m.YELLOW), ")"
                        ),
                    )
                    .arrange(m.DOWN, aligned_edge=m.LEFT)
                    .to_corner(m.UL)
                )

            self.play(m.Write(plane))
            intro = make_readout()
            self.play(m.GrowArrow(original), m.FadeIn(intro))
            self.remove(intro)

            readout = m.always_redraw(make_readout)
            self.add(scaled, original, readout)  # original drawn on top
            self.wait(1)

            for target in (3, 0.5, -4, -2):
                self.play(k.animate.set_value(target), run_time=2)
                self.wait(1)

    _render = Render(
        _ScaleVector, filename="vector_scale", quality=quality.value, theme=theme.value
    )
    _img, _video = _render.render_image(), _render.render_video()

    mo.vstack([mo.image(_img), mo.video(_video)])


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
