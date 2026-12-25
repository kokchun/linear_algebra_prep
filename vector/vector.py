import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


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
    m.config.output_file = "vector.png"

    plane = cartesian_plane(x_range=(-5, 5), y_range=(-3, 5), x_length=14)
    v = Vector2D(plane)

    class Vectors(m.Scene):
        vectors = [v.vector((0, 0), end=(x, y)) for x, y in [(2, 2), (-3, 4)]]

        def construct(self):
            self.add(plane, *self.vectors)

    vectors = Vectors()

    render = Render(vectors)
    mo.image(render.render_image())


@app.cell
def _(m):
    type(m.Scene())


@app.cell
def _(m):
    type(m.Arrow()), isinstance(m.Arrow(), m.Mobject)


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
