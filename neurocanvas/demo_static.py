#!/usr/bin/env python3
"""Static demo showing different visualization modes."""

import numpy as np
from rich.console import Console
from rich.panel import Panel
from rich.layout import Layout
from rich.text import Text
from src.neurocanvas.engines import FractalEngine, ParticleEngine, WaveEngine, PlasmaEngine
from src.neurocanvas.palettes import ColorPalette, get_char_for_value


def render_visualization(engine, palette_name="ocean", gradient="blocks", time=0.0):
    """Render a visualization to text."""
    # Generate data
    data = engine.generate(time)

    # Normalize
    data_min = np.min(data)
    data_max = np.max(data)
    if data_max - data_min > 0:
        normalized = (data - data_min) / (data_max - data_min)
    else:
        normalized = np.zeros_like(data)

    # Create colored ASCII art
    palette = ColorPalette(palette_name)
    lines = []
    for row in normalized:
        line_chars = []
        for value in row:
            char = get_char_for_value(value, gradient)
            color = palette.get_color(value)
            line_chars.append(f"[{color}]{char}[/]")
        lines.append("".join(line_chars))

    return "\n".join(lines)


def main():
    console = Console()

    console.print("\n")
    console.print(Panel.fit(
        "[bold cyan]NeuroCanvas[/bold cyan]\n"
        "[dim]A Terminal-Based Generative Art Studio[/dim]",
        border_style="cyan"
    ))
    console.print("\n")

    # Show different visualizations
    demos = [
        ("Plasma - Classic (Ocean palette)", PlasmaEngine(60, 20), "ocean", 0.0),
        ("Fractal - Mandelbrot (Fire palette)", FractalEngine(60, 20), "fire", 0.0),
        ("Wave - Interference (Cosmic palette)", WaveEngine(60, 20), "cosmic", 0.0),
        ("Particle - Vortex (Neon palette)", ParticleEngine(60, 20), "neon", 1.5),
    ]

    for title, engine, palette_name, time_val in demos:
        # Set up engine mode
        if hasattr(engine, 'mode'):
            if isinstance(engine, ParticleEngine):
                engine.mode = "vortex"
            elif isinstance(engine, WaveEngine):
                engine.mode = "interference"
            elif isinstance(engine, PlasmaEngine):
                engine.mode = "classic"

        # Render
        viz = render_visualization(engine, palette_name, "blocks", time_val)
        console.print(Panel(viz, title=f"[bold]{title}[/bold]", border_style="cyan"))
        console.print("")

    # Show features
    console.print(Panel(
        "[bold yellow]Features:[/bold yellow]\n"
        "• 14 different visualization modes\n"
        "• 10 beautiful color palettes\n"
        "• Real-time 30 FPS animation\n"
        "• Interactive controls (pan, zoom, pause)\n"
        "• Multiple ASCII gradient styles\n\n"
        "[bold green]Try it yourself:[/bold green]\n"
        "[cyan]uv run python main.py[/cyan]",
        title="NeuroCanvas",
        border_style="green"
    ))


if __name__ == "__main__":
    main()
