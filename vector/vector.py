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
    from utils.utils import Render

    theme = mo.ui.dropdown(
        ["latte", "frappe", "macchiato", "mocha", "monokai"],
        value="monokai",
        label="Theme",
    )

    m.config.verbosity = "WARNING"
    m.config.progress_bar = "none"

    theme
    return Render, Vector2D, apply_theme, cartesian_plane, m, mo, theme


@app.cell
def _(apply_theme, theme):
    p = apply_theme(theme.value)
    print(p)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Draw two vectors
    """)


@app.cell
def _(Render, Vector2D, cartesian_plane, m, mo):
    import numpy as np

    m.config.output_file = "vector.png"

    v1 = np.array([2, 2])
    v2 = np.array([-3, 4])

    plane = cartesian_plane(x_range=(-5, 5), y_range=(-3, 5), x_length=14)
    v = Vector2D(plane)

    class Vectors(m.Scene):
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

    vectors = Vectors()

    render = Render(vectors)
    mo.image(render.render_image())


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
    return


@app.cell
def _():
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
