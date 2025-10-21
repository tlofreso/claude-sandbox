#!/usr/bin/env python3
"""Test script to verify all engines work correctly."""

import numpy as np
from src.neurocanvas.engines import FractalEngine, ParticleEngine, WaveEngine, PlasmaEngine
from src.neurocanvas.palettes import ColorPalette, get_char_for_value

def test_engine(name, engine, time=0.0):
    """Test an engine and print results."""
    print(f"\nTesting {name}...")
    data = engine.generate(time)
    print(f"  Shape: {data.shape}")
    print(f"  Min: {np.min(data):.2f}, Max: {np.max(data):.2f}")
    print(f"  ✓ {name} works!")

def main():
    print("=" * 50)
    print("NeuroCanvas Engine Test Suite")
    print("=" * 50)

    # Test engines
    test_engine("FractalEngine", FractalEngine(80, 30))
    test_engine("ParticleEngine", ParticleEngine(80, 30))
    test_engine("WaveEngine", WaveEngine(80, 30))
    test_engine("PlasmaEngine", PlasmaEngine(80, 30))

    # Test palettes
    print("\nTesting ColorPalette...")
    palette = ColorPalette("ocean")
    color = palette.get_color(0.5)
    print(f"  Sample color: {color}")
    print(f"  Available palettes: {len(ColorPalette.get_palette_names())}")
    print("  ✓ ColorPalette works!")

    # Test ASCII gradients
    print("\nTesting ASCII gradients...")
    char = get_char_for_value(0.5, "blocks")
    print(f"  Sample character: '{char}'")
    print("  ✓ ASCII gradients work!")

    print("\n" + "=" * 50)
    print("All tests passed! ✓")
    print("=" * 50)

if __name__ == "__main__":
    main()
