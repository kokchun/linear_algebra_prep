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
    from manim import Scene, Create, Circle
    import marimo as mo 

    class Demo(Scene):
        def construct(self):
            self.play(Create(Circle()))

    scene = Demo()
    scene.render()
    mo.video(src=str(scene.renderer.file_writer.movie_file_path), controls=True, autoplay=True, loop=True)
    return (mo,)


@app.cell
def _(mo):
    flavor = mo.ui.dropdown(["latte", "frappe", "macchiato", "mocha"], value="mocha", label="Theme")
    flavor
    return (flavor,)


@app.cell
def _(flavor):
    flavor.value


@app.cell
def _(flavor):
    from themes.catpuccin import apply_theme

    apply_theme(flavor.value)


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
