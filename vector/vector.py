import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium", auto_download=["ipynb"])


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Vector
    """)


@app.cell
def _():
    import warnings

    warnings.filterwarnings("ignore", category=SyntaxWarning)
    import marimo as mo
    from manim import Circle, Create, Scene

    class Demo(Scene):
        def construct(self):
            self.play(Create(Circle()))

    scene = Demo()
    scene.render()
    mo.video(
        src=str(scene.renderer.file_writer.movie_file_path),
        controls=True,
        autoplay=True,
        loop=True,
    )
    return (mo,)


@app.cell
def _():
    return


@app.cell
def _():
    return


@app.cell
def _():
    import marimo as mo

    return (mo,)


if __name__ == "__main__":
    app.run()
