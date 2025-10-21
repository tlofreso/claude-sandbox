"""Particle system engine for dynamic visualizations."""

import numpy as np
from typing import Tuple


class ParticleEngine:
    """Generate beautiful particle system animations."""

    def __init__(self, width: int = 120, height: int = 40, num_particles: int = 200):
        self.width = width
        self.height = height
        self.num_particles = num_particles

        # Initialize particles
        self.positions = np.random.rand(num_particles, 2)
        self.positions[:, 0] *= width
        self.positions[:, 1] *= height

        self.velocities = np.random.randn(num_particles, 2) * 0.5
        self.life = np.random.rand(num_particles)
        self.mode = "flow"

    def update_flow(self, time: float):
        """Update particles in flow field mode."""
        # Create flow field based on position and time
        x = self.positions[:, 0] / self.width * 4 * np.pi
        y = self.positions[:, 1] / self.height * 4 * np.pi

        # Beautiful flowing patterns
        fx = np.sin(y + time) * np.cos(x * 2 + time * 0.5)
        fy = np.cos(x + time) * np.sin(y * 2 + time * 0.5)

        self.velocities[:, 0] = fx * 2
        self.velocities[:, 1] = fy * 2

    def update_vortex(self, time: float):
        """Update particles in vortex mode."""
        # Center of vortex
        cx = self.width / 2 + np.sin(time * 0.5) * self.width * 0.2
        cy = self.height / 2 + np.cos(time * 0.3) * self.height * 0.2

        # Vector to center
        dx = cx - self.positions[:, 0]
        dy = cy - self.positions[:, 1]
        dist = np.sqrt(dx**2 + dy**2) + 0.1

        # Vortex force (tangential + inward)
        angle = np.arctan2(dy, dx)
        self.velocities[:, 0] = -np.sin(angle) * 20 / dist + dx * 0.01
        self.velocities[:, 1] = np.cos(angle) * 20 / dist + dy * 0.01

    def update_attractor(self, time: float):
        """Update particles with strange attractor."""
        # Lorenz-like attractor
        x = self.positions[:, 0] - self.width / 2
        y = self.positions[:, 1] - self.height / 2

        sigma = 10.0
        rho = 28.0
        beta = 8.0 / 3.0

        dx = sigma * (y - x) * 0.01
        dy = (x * (rho - y) - y) * 0.01

        self.velocities[:, 0] = dx
        self.velocities[:, 1] = dy

    def generate(self, time: float = 0.0) -> np.ndarray:
        """Generate particle visualization.

        Args:
            time: Animation time parameter

        Returns:
            2D array of particle density
        """
        # Update velocities based on mode
        if self.mode == "flow":
            self.update_flow(time)
        elif self.mode == "vortex":
            self.update_vortex(time)
        elif self.mode == "attractor":
            self.update_attractor(time)

        # Update positions
        self.positions += self.velocities * 0.1

        # Update life
        self.life -= 0.01
        dead = self.life <= 0

        # Respawn dead particles
        if np.any(dead):
            self.positions[dead] = np.random.rand(np.sum(dead), 2)
            self.positions[dead, 0] *= self.width
            self.positions[dead, 1] *= self.height
            self.life[dead] = 1.0

        # Wrap around edges
        self.positions[:, 0] = np.mod(self.positions[:, 0], self.width)
        self.positions[:, 1] = np.mod(self.positions[:, 1], self.height)

        # Create density field
        result = np.zeros((self.height, self.width))

        # Add particles with trails
        for i, (x, y) in enumerate(self.positions):
            ix, iy = int(x), int(y)
            if 0 <= ix < self.width and 0 <= iy < self.height:
                result[iy, ix] += self.life[i]

                # Add trail
                trail_len = 3
                for t in range(1, trail_len):
                    tx = int(x - self.velocities[i, 0] * t * 0.5)
                    ty = int(y - self.velocities[i, 1] * t * 0.5)
                    if 0 <= tx < self.width and 0 <= ty < self.height:
                        result[ty, tx] += self.life[i] * (1 - t / trail_len) * 0.5

        return result
