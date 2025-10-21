"""Wave interference engine for mesmerizing patterns."""

import numpy as np
from typing import List, Tuple


class WaveEngine:
    """Generate beautiful wave interference patterns."""

    def __init__(self, width: int = 120, height: int = 40):
        self.width = width
        self.height = height
        self.sources: List[Tuple[float, float, float]] = []
        self.mode = "interference"

        # Create coordinate grids
        x = np.linspace(0, width, width)
        y = np.linspace(0, height, height)
        self.X, self.Y = np.meshgrid(x, y)

    def add_source(self, x: float, y: float, frequency: float = 1.0):
        """Add a wave source."""
        self.sources.append((x, y, frequency))

    def clear_sources(self):
        """Clear all wave sources."""
        self.sources = []

    def generate_interference(self, time: float) -> np.ndarray:
        """Generate wave interference pattern."""
        result = np.zeros((self.height, self.width))

        # Animated sources
        num_sources = 5
        for i in range(num_sources):
            angle = time + i * 2 * np.pi / num_sources
            x = self.width / 2 + np.cos(angle) * self.width * 0.3
            y = self.height / 2 + np.sin(angle) * self.height * 0.3

            # Distance from source
            dist = np.sqrt((self.X - x)**2 + (self.Y - y)**2)

            # Wave equation
            wave = np.sin(dist * 0.5 - time * 3)
            result += wave

        return result

    def generate_ripples(self, time: float) -> np.ndarray:
        """Generate concentric ripples."""
        result = np.zeros((self.height, self.width))

        # Multiple ripple centers
        centers = [
            (self.width * 0.3, self.height * 0.5),
            (self.width * 0.7, self.height * 0.5),
        ]

        for cx, cy in centers:
            dist = np.sqrt((self.X - cx)**2 + (self.Y - cy)**2)
            ripple = np.sin(dist * 0.8 - time * 4) * np.exp(-dist * 0.03)
            result += ripple

        return result

    def generate_standing(self, time: float) -> np.ndarray:
        """Generate standing wave patterns."""
        # Standing waves in X and Y
        wave_x = np.sin(self.X * 0.3 + time) * np.cos(self.Y * 0.2)
        wave_y = np.cos(self.X * 0.2) * np.sin(self.Y * 0.3 + time * 1.5)

        return wave_x + wave_y

    def generate_chladni(self, time: float) -> np.ndarray:
        """Generate Chladni plate patterns."""
        # Simulate vibrating plate modes
        m, n = 3, 2
        pattern = np.sin(m * np.pi * self.X / self.width) * \
                  np.sin(n * np.pi * self.Y / self.height) * \
                  np.cos(time * 2)

        # Add another mode
        m2, n2 = 2, 3
        pattern += np.sin(m2 * np.pi * self.X / self.width) * \
                   np.sin(n2 * np.pi * self.Y / self.height) * \
                   np.sin(time * 2.5)

        return pattern

    def generate(self, time: float = 0.0) -> np.ndarray:
        """Generate wave visualization.

        Args:
            time: Animation time parameter

        Returns:
            2D array of wave amplitudes
        """
        if self.mode == "interference":
            return self.generate_interference(time)
        elif self.mode == "ripples":
            return self.generate_ripples(time)
        elif self.mode == "standing":
            return self.generate_standing(time)
        elif self.mode == "chladni":
            return self.generate_chladni(time)
        else:
            return self.generate_interference(time)
