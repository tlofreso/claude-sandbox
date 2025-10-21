"""Main Textual application for NeuroCanvas."""

import time
from textual.app import App, ComposeResult
from textual.containers import Container, Horizontal, Vertical
from textual.widgets import Header, Footer, Static, Button, Select, Label
from textual.reactive import reactive
from rich.text import Text
from rich.panel import Panel
from rich.console import RenderableType
import numpy as np

from .engines import FractalEngine, ParticleEngine, WaveEngine, PlasmaEngine
from .palettes import ColorPalette, get_char_for_value


class Canvas(Static):
    """Rendering canvas for generative art."""

    data = reactive(None)
    palette = reactive("ocean")
    gradient = reactive("blocks")

    def __init__(self, width: int = 120, height: int = 40, **kwargs):
        super().__init__(**kwargs)
        self.canvas_width = width
        self.canvas_height = height
        self.color_palette = ColorPalette("ocean")

    def watch_palette(self, new_palette: str):
        """Update palette when changed."""
        self.color_palette.set_palette(new_palette)

    def render(self) -> RenderableType:
        """Render the canvas with current data."""
        if self.data is None:
            return Panel(
                "Initializing...",
                title="NeuroCanvas",
                border_style="cyan"
            )

        # Normalize data to 0-1
        data_min = np.min(self.data)
        data_max = np.max(self.data)
        if data_max - data_min > 0:
            normalized = (self.data - data_min) / (data_max - data_min)
        else:
            normalized = np.zeros_like(self.data)

        # Create text representation
        lines = []
        for row in normalized:
            line_chars = []
            for value in row:
                char = get_char_for_value(value, self.gradient)
                # Get color
                color = self.color_palette.get_color(value)
                line_chars.append(f"[{color}]{char}[/]")
            lines.append("".join(line_chars))

        content = "\n".join(lines)
        return Panel(
            content,
            title="[bold cyan]NeuroCanvas[/]",
            border_style="cyan",
            padding=(0, 1)
        )


class ControlPanel(Static):
    """Control panel for visualization settings."""

    def compose(self) -> ComposeResult:
        """Create child widgets."""
        yield Label("🎨 [bold]Visualization Engine[/]")
        yield Select(
            [
                ("Fractal - Mandelbrot", "fractal_mandelbrot"),
                ("Fractal - Julia Set", "fractal_julia"),
                ("Particles - Flow Field", "particle_flow"),
                ("Particles - Vortex", "particle_vortex"),
                ("Particles - Attractor", "particle_attractor"),
                ("Waves - Interference", "wave_interference"),
                ("Waves - Ripples", "wave_ripples"),
                ("Waves - Standing Waves", "wave_standing"),
                ("Waves - Chladni Patterns", "wave_chladni"),
                ("Plasma - Classic", "plasma_classic"),
                ("Plasma - Tunnel", "plasma_tunnel"),
                ("Plasma - Nebula", "plasma_nebula"),
                ("Plasma - Hypnotic", "plasma_hypnotic"),
                ("Plasma - Matrix", "plasma_matrix"),
            ],
            value="plasma_classic",
            id="engine_select"
        )

        yield Label("\n🎨 [bold]Color Palette[/]")
        yield Select(
            [(name.title(), name) for name in ColorPalette.get_palette_names()],
            value="ocean",
            id="palette_select"
        )

        yield Label("\n🎨 [bold]ASCII Gradient[/]")
        yield Select(
            [
                ("Blocks", "blocks"),
                ("Simple", "simple"),
                ("Shades", "shades"),
                ("Dots", "dots"),
                ("Geometric", "geometric"),
            ],
            value="blocks",
            id="gradient_select"
        )

        yield Label("\n⚡ [bold]Controls[/]")
        yield Button("Pause/Resume", id="pause_button", variant="primary")
        yield Button("Reset View", id="reset_button", variant="default")


class StatsPanel(Static):
    """Display statistics and information."""

    fps = reactive(0.0)
    mode = reactive("Unknown")
    palette = reactive("ocean")

    def render(self) -> RenderableType:
        """Render statistics."""
        content = f"""[bold cyan]Statistics[/]

[yellow]FPS:[/] {self.fps:.1f}
[yellow]Mode:[/] {self.mode}
[yellow]Palette:[/] {self.palette.title()}

[dim]Press Q to quit
Arrow keys to pan (fractal mode)
+/- to zoom (fractal mode)[/]
"""
        return Panel(content, title="Info", border_style="green")


class NeuroCanvasApp(App):
    """A terminal-based generative art studio."""

    CSS = """
    Screen {
        layout: grid;
        grid-size: 3 2;
        grid-columns: 1fr 3fr 1fr;
        grid-rows: 1fr auto;
    }

    Canvas {
        column-span: 1;
        row-span: 2;
        height: 100%;
    }

    ControlPanel {
        padding: 1 2;
        background: $panel;
        border: solid $primary;
    }

    StatsPanel {
        padding: 1 2;
        background: $panel;
        border: solid green;
    }

    Button {
        margin: 1 0;
        width: 100%;
    }

    Select {
        margin: 0 0 1 0;
        width: 100%;
    }

    Label {
        margin: 0 0 0 0;
    }
    """

    BINDINGS = [
        ("q", "quit", "Quit"),
        ("space", "toggle_pause", "Pause"),
        ("up", "pan_up", "Pan Up"),
        ("down", "pan_down", "Pan Down"),
        ("left", "pan_left", "Pan Left"),
        ("right", "pan_right", "Pan Right"),
        ("+", "zoom_in", "Zoom In"),
        ("-", "zoom_out", "Zoom Out"),
    ]

    def __init__(self, width: int = 160, height: int = 45):
        super().__init__()
        self.canvas_width = width
        self.canvas_height = height
        self.start_time = time.time()
        self.paused = False
        self.pause_time = 0.0

        # Initialize engines
        self.fractal_engine = FractalEngine(width, height)
        self.particle_engine = ParticleEngine(width, height)
        self.wave_engine = WaveEngine(width, height)
        self.plasma_engine = PlasmaEngine(width, height)

        self._current_engine = self.plasma_engine
        self._current_mode = "plasma_classic"

        # Performance tracking
        self.frame_times = []
        self.max_frame_times = 30

    def compose(self) -> ComposeResult:
        """Create child widgets."""
        yield Header()
        yield ControlPanel()
        yield Canvas(self.canvas_width, self.canvas_height, id="canvas")
        yield StatsPanel()
        yield Footer()

    def get_elapsed_time(self) -> float:
        """Get elapsed time accounting for pauses."""
        if self.paused:
            return self.pause_time
        return time.time() - self.start_time

    def update_engine(self, mode: str):
        """Update the active engine based on mode."""
        self._current_mode = mode

        if mode.startswith("fractal"):
            self._current_engine = self.fractal_engine
            if "julia" in mode:
                self.fractal_engine.mode = "julia"
            else:
                self.fractal_engine.mode = "mandelbrot"

        elif mode.startswith("particle"):
            self._current_engine = self.particle_engine
            if "flow" in mode:
                self.particle_engine.mode = "flow"
            elif "vortex" in mode:
                self.particle_engine.mode = "vortex"
            elif "attractor" in mode:
                self.particle_engine.mode = "attractor"

        elif mode.startswith("wave"):
            self._current_engine = self.wave_engine
            if "ripples" in mode:
                self.wave_engine.mode = "ripples"
            elif "standing" in mode:
                self.wave_engine.mode = "standing"
            elif "chladni" in mode:
                self.wave_engine.mode = "chladni"
            else:
                self.wave_engine.mode = "interference"

        elif mode.startswith("plasma"):
            self._current_engine = self.plasma_engine
            if "tunnel" in mode:
                self.plasma_engine.mode = "tunnel"
            elif "nebula" in mode:
                self.plasma_engine.mode = "nebula"
            elif "hypnotic" in mode:
                self.plasma_engine.mode = "hypnotic"
            elif "matrix" in mode:
                self.plasma_engine.mode = "matrix"
            else:
                self.plasma_engine.mode = "classic"

    def on_mount(self) -> None:
        """Set up the application on mount."""
        self.update_timer = self.set_interval(1/30, self.update_visualization)

    def update_visualization(self) -> None:
        """Update the visualization."""
        frame_start = time.time()

        # Generate new frame
        elapsed = self.get_elapsed_time()
        data = self._current_engine.generate(elapsed)

        # Update canvas
        canvas = self.query_one("#canvas", Canvas)
        canvas.data = data

        # Update stats
        stats = self.query_one(StatsPanel)
        stats.mode = self._current_mode.replace("_", " ").title()

        # Calculate FPS
        frame_time = time.time() - frame_start
        self.frame_times.append(frame_time)
        if len(self.frame_times) > self.max_frame_times:
            self.frame_times.pop(0)

        avg_frame_time = sum(self.frame_times) / len(self.frame_times)
        stats.fps = 1.0 / avg_frame_time if avg_frame_time > 0 else 0.0

    def on_select_changed(self, event: Select.Changed) -> None:
        """Handle select widget changes."""
        if event.select.id == "engine_select":
            self.update_engine(event.value)
        elif event.select.id == "palette_select":
            canvas = self.query_one("#canvas", Canvas)
            canvas.palette = event.value
            stats = self.query_one(StatsPanel)
            stats.palette = event.value
        elif event.select.id == "gradient_select":
            canvas = self.query_one("#canvas", Canvas)
            canvas.gradient = event.value

    def on_button_pressed(self, event: Button.Pressed) -> None:
        """Handle button presses."""
        if event.button.id == "pause_button":
            self.action_toggle_pause()
        elif event.button.id == "reset_button":
            self.action_reset()

    def action_toggle_pause(self) -> None:
        """Toggle pause state."""
        if self.paused:
            # Resume
            self.start_time = time.time() - self.pause_time
            self.paused = False
        else:
            # Pause
            self.pause_time = self.get_elapsed_time()
            self.paused = True

    def action_reset(self) -> None:
        """Reset the visualization."""
        self.start_time = time.time()
        self.pause_time = 0.0
        if isinstance(self._current_engine, FractalEngine):
            self._current_engine.zoom = 1.0
            self._current_engine.center_x = -0.5
            self._current_engine.center_y = 0.0

    def action_pan_up(self) -> None:
        """Pan up (fractal mode)."""
        if isinstance(self._current_engine, FractalEngine):
            self._current_engine.pan(0, -0.1)

    def action_pan_down(self) -> None:
        """Pan down (fractal mode)."""
        if isinstance(self._current_engine, FractalEngine):
            self._current_engine.pan(0, 0.1)

    def action_pan_left(self) -> None:
        """Pan left (fractal mode)."""
        if isinstance(self._current_engine, FractalEngine):
            self._current_engine.pan(-0.1, 0)

    def action_pan_right(self) -> None:
        """Pan right (fractal mode)."""
        if isinstance(self._current_engine, FractalEngine):
            self._current_engine.pan(0.1, 0)

    def action_zoom_in(self) -> None:
        """Zoom in (fractal mode)."""
        if isinstance(self._current_engine, FractalEngine):
            self._current_engine.zoom_in(1.5)

    def action_zoom_out(self) -> None:
        """Zoom out (fractal mode)."""
        if isinstance(self._current_engine, FractalEngine):
            self._current_engine.zoom_out(1.5)


def run():
    """Run the NeuroCanvas application."""
    app = NeuroCanvasApp()
    app.run()
