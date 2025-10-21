"""Plasma effect engine for psychedelic patterns."""

import numpy as np


class PlasmaEngine:
    """Generate mesmerizing plasma effects."""

    def __init__(self, width: int = 120, height: int = 40):
        self.width = width
        self.height = height

        # Create coordinate grids
        x = np.linspace(0, width, width)
        y = np.linspace(0, height, height)
        self.X, self.Y = np.meshgrid(x, y)

        self.mode = "classic"

    def generate_classic(self, time: float) -> np.ndarray:
        """Generate classic plasma effect."""
        # Multiple sine waves with different frequencies
        plasma = np.sin(self.X * 0.2 + time)
        plasma += np.sin(self.Y * 0.3 - time * 1.5)
        plasma += np.sin((self.X + self.Y) * 0.15 + time * 2)
        plasma += np.sin(np.sqrt(self.X**2 + self.Y**2) * 0.1 + time * 1.3)

        return plasma

    def generate_tunnel(self, time: float) -> np.ndarray:
        """Generate tunnel effect."""
        # Center coordinates
        cx = self.width / 2
        cy = self.height / 2

        # Distance and angle from center
        dx = self.X - cx
        dy = self.Y - cy
        dist = np.sqrt(dx**2 + dy**2) + 0.1
        angle = np.arctan2(dy, dx)

        # Tunnel pattern
        tunnel = np.sin(dist * 0.3 - time * 3)
        tunnel += np.sin(angle * 5 + time * 2)
        tunnel += np.sin(1 / dist * 20 + time)

        return tunnel

    def generate_nebula(self, time: float) -> np.ndarray:
        """Generate nebula-like pattern."""
        # Multiple layers of noise-like patterns
        layer1 = np.sin(self.X * 0.1 + time) * np.cos(self.Y * 0.15 - time * 0.5)
        layer2 = np.sin(self.X * 0.25 - time * 1.5) * np.sin(self.Y * 0.2 + time)

        # Distance modulation
        cx = self.width / 2 + np.sin(time * 0.5) * self.width * 0.2
        cy = self.height / 2 + np.cos(time * 0.3) * self.height * 0.2
        dist = np.sqrt((self.X - cx)**2 + (self.Y - cy)**2)

        layer3 = np.sin(dist * 0.2 - time * 2) * np.exp(-dist * 0.02)

        return layer1 + layer2 + layer3

    def generate_hypnotic(self, time: float) -> np.ndarray:
        """Generate hypnotic spiral pattern."""
        cx = self.width / 2
        cy = self.height / 2

        dx = self.X - cx
        dy = self.Y - cy
        dist = np.sqrt(dx**2 + dy**2) + 0.1
        angle = np.arctan2(dy, dx)

        # Spiral
        spiral = np.sin(dist * 0.3 - angle * 3 - time * 3)
        spiral += np.sin(dist * 0.5 + angle * 5 + time * 2)

        return spiral

    def generate_matrix(self, time: float) -> np.ndarray:
        """Generate matrix-style digital rain effect."""
        # Vertical scanning pattern
        scan = np.sin(self.Y * 0.5 - time * 5)
        scan += np.sin(self.X * 0.3 + time * 2)

        # Digital noise
        noise = np.sin(self.X * self.Y * 0.001 + time * 10)

        return scan + noise * 0.5

    def generate(self, time: float = 0.0) -> np.ndarray:
        """Generate plasma visualization.

        Args:
            time: Animation time parameter

        Returns:
            2D array of plasma values
        """
        if self.mode == "classic":
            return self.generate_classic(time)
        elif self.mode == "tunnel":
            return self.generate_tunnel(time)
        elif self.mode == "nebula":
            return self.generate_nebula(time)
        elif self.mode == "hypnotic":
            return self.generate_hypnotic(time)
        elif self.mode == "matrix":
            return self.generate_matrix(time)
        else:
            return self.generate_classic(time)
