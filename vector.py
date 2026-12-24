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
    from utils.utils import cartesian_plane

    theme = mo.ui.dropdown(
        ["latte", "frappe", "macchiato", "mocha", "monokai"],
        value="monokai",
        label="Theme",
    )

    theme
    return apply_theme, cartesian_plane, m, mo, theme


@app.cell
def _(apply_theme, theme):
    p = apply_theme(theme.value)
    print(p)


@app.cell
def _(cartesian_plane, m, mo):
    m.config.output_file = "vectors.png"

    plane = cartesian_plane()

    class Vectors(m.Scene):
        def construct(self):
            self.add(plane)

    vectors = Vectors()

    image_path = vectors.renderer.file_writer.image_file_path

    print(isinstance(vectors, m.Scene))
    print(image_path)

    mo.image(image_path)
    return (image_path,)


@app.cell
def _(m):
    type(m.Scene())


@app.cell
def _(image_path):
    image_path


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
