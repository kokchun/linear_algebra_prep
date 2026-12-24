import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Vectors
    """)


@app.cell
def _():
    import manim as m
    import marimo as mo

    return m, mo


@app.cell
def _(m):
    class Vectors(m.Scene):
        def construct(self):
            plane = m.NumberPlane(x_range=[-7, 7], y_range=[-5, 5])
            self.add(plane)

    vectors = Vectors()
    vectors.render()

    vectors.renderer.file_writer.image_file_path


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
