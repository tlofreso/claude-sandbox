"""Fractal generation engine for Mandelbrot and Julia sets."""

import numpy as np
from typing import Tuple


class FractalEngine:
    """Generate beautiful fractal patterns."""

    def __init__(self, width: int = 120, height: int = 40):
        self.width = width
        self.height = height
        self.zoom = 1.0
        self.center_x = -0.5
        self.center_y = 0.0
        self.max_iter = 50
        self.julia_c = complex(-0.4, 0.6)
        self.mode = "mandelbrot"

    def set_julia_constant(self, real: float, imag: float):
        """Set the constant for Julia set generation."""
        self.julia_c = complex(real, imag)

    def mandelbrot(self, c: complex) -> int:
        """Calculate iterations for Mandelbrot set."""
        z = 0
        for n in range(self.max_iter):
            if abs(z) > 2:
                return n
            z = z*z + c
        return self.max_iter

    def julia(self, z: complex) -> int:
        """Calculate iterations for Julia set."""
        for n in range(self.max_iter):
            if abs(z) > 2:
                return n
            z = z*z + self.julia_c
        return self.max_iter

    def generate(self, time: float = 0.0) -> np.ndarray:
        """Generate fractal pattern.

        Args:
            time: Animation time parameter

        Returns:
            2D array of iteration counts
        """
        # Create coordinate arrays
        x = np.linspace(
            self.center_x - 2/self.zoom,
            self.center_x + 2/self.zoom,
            self.width
        )
        y = np.linspace(
            self.center_y - 1.5/self.zoom,
            self.center_y + 1.5/self.zoom,
            self.height
        )

        # Animate Julia set constant
        if self.mode == "julia":
            angle = time * 0.5
            self.julia_c = complex(
                0.7885 * np.cos(angle),
                0.7885 * np.sin(angle)
            )

        # Generate fractal
        result = np.zeros((self.height, self.width))

        for i, yi in enumerate(y):
            for j, xi in enumerate(x):
                c = complex(xi, yi)
                if self.mode == "mandelbrot":
                    result[i, j] = self.mandelbrot(c)
                else:
                    result[i, j] = self.julia(c)

        return result

    def zoom_in(self, factor: float = 1.5):
        """Zoom into the fractal."""
        self.zoom *= factor

    def zoom_out(self, factor: float = 1.5):
        """Zoom out of the fractal."""
        self.zoom /= factor

    def pan(self, dx: float, dy: float):
        """Pan the view."""
        self.center_x += dx / self.zoom
        self.center_y += dy / self.zoom
