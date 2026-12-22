from manim import *
from pathlib import Path

PALETTES = {
    "latte": dict(
        rosewater="#dc8a78",
        flamingo="#dd7878",
        pink="#ea76cb",
        mauve="#8839ef",
        red="#d20f39",
        maroon="#e64553",
        peach="#fe640b",
        yellow="#df8e1d",
        green="#40a02b",
        teal="#179299",
        sky="#04a5e5",
        sapphire="#209fb5",
        blue="#1e66f5",
        lavender="#7287fd",
        text="#4c4f69",
        subtext="#6c6f85",
        overlay="#9ca0b0",
        surface="#ccd0da",
        base="#eff1f5",
        mantle="#e6e9ef",
        crust="#dce0e8",
    ),
    "frappe": dict(
        rosewater="#f2d5cf",
        flamingo="#eebebe",
        pink="#f4b8e4",
        mauve="#ca9ee6",
        red="#e78284",
        maroon="#ea999c",
        peach="#ef9f76",
        yellow="#e5c890",
        green="#a6d189",
        teal="#81c8be",
        sky="#99d1db",
        sapphire="#85c1dc",
        blue="#8caaee",
        lavender="#babbf1",
        text="#c6d0f5",
        subtext="#a5adce",
        overlay="#737994",
        surface="#414559",
        base="#303446",
        mantle="#292c3c",
        crust="#232634",
    ),
    "macchiato": dict(
        rosewater="#f4dbd6",
        flamingo="#f0c6c6",
        pink="#f5bde6",
        mauve="#c6a0f6",
        red="#ed8796",
        maroon="#ee99a0",
        peach="#f5a97f",
        yellow="#eed49f",
        green="#a6da95",
        teal="#8bd5ca",
        sky="#91d7e3",
        sapphire="#7dc4e4",
        blue="#8aadf4",
        lavender="#b7bdf8",
        text="#cad3f5",
        subtext="#a5adcb",
        overlay="#6e738d",
        surface="#363a4f",
        base="#24273a",
        mantle="#1e2030",
        crust="#181926",
    ),
    "mocha": dict(
        rosewater="#f5e0dc",
        flamingo="#f2cdcd",
        pink="#f5c2e7",
        mauve="#cba6f7",
        red="#f38ba8",
        maroon="#eba0ac",
        peach="#fab387",
        yellow="#f9e2af",
        green="#a6e3a1",
        teal="#94e2d5",
        sky="#89dceb",
        sapphire="#74c7ec",
        blue="#89b4fa",
        lavender="#b4befe",
        text="#cdd6f4",
        subtext="#a6adc8",
        overlay="#6c7086",
        surface="#313244",
        base="#1e1e2e",
        mantle="#181825",
        crust="#11111b",
    ),
}


def apply_theme(name: str = "mocha"):
    cfg_dir = Path(__file__).parent
    p = PALETTES[name]
    config.digest_file(f"{cfg_dir}/{name}.cfg")
    config.background_color = p["base"]

    Mobject.set_default(color=p["text"])
    VMobject.set_default(color=p["text"])
    Text.set_default(color=p["text"])
    Tex.set_default(color=p["text"])
    MathTex.set_default(color=p["text"])
    Line.set_default(color=p["text"])
    Arrow.set_default(color=p["mauve"])
    Circle.set_default(color=p["blue"])
    Square.set_default(color=p["green"])
    Rectangle.set_default(color=p["peach"])
    Dot.set_default(color=p["peach"])
    Axes.set_default(axis_config={"color": p["overlay"]})
    NumberPlane.set_default(
        background_line_style={
            "stroke_color": p["surface"],
            "stroke_width": 1,
            "stroke_opacity": 1,
        },
        axis_config={"color": p["overlay"]},
    )
    return p
