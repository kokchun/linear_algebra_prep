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

    theme = mo.ui.dropdown(
        ["latte", "frappe", "macchiato", "mocha", "monokai"],
        value="monokai",
        label="Theme",
    )

    theme
    return apply_theme, m, mo, theme


@app.cell
def _(apply_theme, theme):
    p = apply_theme(theme.value)
    print(p)
    return (p,)


@app.cell
def _(m, mo, p):
    m.config.output_file = "vectors.png"

    class Vectors(m.Scene):
        def construct(self):
            plane = m.NumberPlane(
                x_range=[-7, 7],
                y_range=[-5, 5],
                y_length=7.5,
                axis_config={
                    "include_tip": True,
                    "tip_width": 0.15,
                    "tip_height": 0.15,
                },
                x_axis_config={"color": p["green"]},
            )
            self.add(plane)

    vectors = Vectors()
    vectors.render()
    image_path = vectors.renderer.file_writer.image_file_path

    print(image_path)

    mo.image(image_path)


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
