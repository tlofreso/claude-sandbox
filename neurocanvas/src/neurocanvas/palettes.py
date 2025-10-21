"""Color palette system for beautiful visualizations."""

import numpy as np
from rich.color import Color
from typing import List


class ColorPalette:
    """Manage color palettes for visualizations."""

    PALETTES = {
        "ocean": [
            "#000428", "#004e92", "#0077be", "#00a8cc",
            "#00d4ff", "#5edfff", "#a8edff", "#ffffff"
        ],
        "fire": [
            "#000000", "#1a0000", "#4a0000", "#8b0000",
            "#ff0000", "#ff4500", "#ffa500", "#ffff00"
        ],
        "forest": [
            "#0a0e27", "#1a3a2e", "#16502d", "#0e8e3e",
            "#3cb371", "#90ee90", "#adff2f", "#ffff00"
        ],
        "sunset": [
            "#0d1b2a", "#1b263b", "#415a77", "#778da9",
            "#e07a5f", "#f2cc8f", "#ffd166", "#fff8dc"
        ],
        "cosmic": [
            "#0b0033", "#1a0052", "#2e0070", "#5a189a",
            "#7209b7", "#b185db", "#d8b4f8", "#f8e9ff"
        ],
        "neon": [
            "#000000", "#0a0a23", "#1a1a4a", "#ff006e",
            "#fb5607", "#ffbe0b", "#8338ec", "#3a86ff"
        ],
        "matrix": [
            "#000000", "#001a00", "#003300", "#004d00",
            "#006600", "#00ff00", "#66ff66", "#ccffcc"
        ],
        "vaporwave": [
            "#0d0221", "#2d1e4d", "#5b3758", "#f72585",
            "#b5179e", "#7209b7", "#560bad", "#3a0ca3"
        ],
        "rainbow": [
            "#9400d3", "#4b0082", "#0000ff", "#00ff00",
            "#ffff00", "#ff7f00", "#ff0000", "#ffffff"
        ],
        "monochrome": [
            "#000000", "#1a1a1a", "#333333", "#4d4d4d",
            "#666666", "#999999", "#cccccc", "#ffffff"
        ],
    }

    def __init__(self, palette_name: str = "ocean"):
        self.set_palette(palette_name)

    def set_palette(self, palette_name: str):
        """Set the active color palette."""
        if palette_name not in self.PALETTES:
            palette_name = "ocean"
        self.current_palette = palette_name
        self.colors = self.PALETTES[palette_name]

    def get_color(self, value: float) -> str:
        """Get color for a normalized value (0-1).

        Args:
            value: Normalized value between 0 and 1

        Returns:
            Hex color string
        """
        value = np.clip(value, 0, 1)
        idx = value * (len(self.colors) - 1)
        low_idx = int(idx)
        high_idx = min(low_idx + 1, len(self.colors) - 1)

        # Interpolate between colors if needed
        if low_idx == high_idx:
            return self.colors[low_idx]

        # Simple interpolation - just return the lower color
        # (proper RGB interpolation would be more complex)
        return self.colors[low_idx]

    def get_rich_color(self, value: float) -> Color:
        """Get Rich Color object for a normalized value."""
        hex_color = self.get_color(value)
        return Color.from_rgb(
            int(hex_color[1:3], 16),
            int(hex_color[3:5], 16),
            int(hex_color[5:7], 16)
        )

    @classmethod
    def get_palette_names(cls) -> List[str]:
        """Get list of available palette names."""
        return list(cls.PALETTES.keys())


# Character gradients for ASCII rendering
ASCII_GRADIENTS = {
    "simple": " .:;+=xX$#",
    "blocks": " ░▒▓█",
    "detailed": " .'`^\",:;Il!i><~+_-?][}{1)(|/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$",
    "dots": " ⋅∘∙●⬤",
    "shades": " ▁▂▃▄▅▆▇█",
    "geometric": " ▖▗▘▙▚▛▜▝▞▟",
}


def get_char_for_value(value: float, gradient: str = "blocks") -> str:
    """Get ASCII character for a normalized value.

    Args:
        value: Normalized value between 0 and 1
        gradient: Gradient name from ASCII_GRADIENTS

    Returns:
        ASCII character
    """
    if gradient not in ASCII_GRADIENTS:
        gradient = "blocks"

    chars = ASCII_GRADIENTS[gradient]
    value = np.clip(value, 0, 1)
    idx = int(value * (len(chars) - 1))
    return chars[idx]
