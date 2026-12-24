import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium", auto_download=["ipynb"])


@app.cell
def _():
    import marimo as mo

    flavor = mo.ui.dropdown(
        ["latte", "frappe", "macchiato", "mocha", "monokai"],
        value="monokai",
        label="Theme",
    )
    flavor
    return flavor, mo


@app.cell
def _(flavor):
    from themes.themes import apply_theme

    p = apply_theme(flavor.value)


@app.cell
def _(mo):
    import warnings

    warnings.filterwarnings("ignore", category=SyntaxWarning)
    from manim import Scene, Create, Circle, Dot

    class Demo(Scene):
        def construct(self):
            self.play(Create(Circle()), Create(Dot()))

    scene = Demo()
    scene.render()
    mo.video(
        src=str(scene.renderer.file_writer.movie_file_path),
        controls=True,
        autoplay=True,
        loop=True,
    )


@app.cell
def _(flavor):
    flavor.value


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
