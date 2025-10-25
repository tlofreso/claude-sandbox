#!/usr/bin/env python3
"""Quick test of core functionality."""

import os
import tempfile
from datetime import date

from models import Habit, UserProfile, Decoration
from storage import DataStore
from decorations import get_catalog

def test_habit_tracking():
    """Test habit creation and completion."""
    print("Testing habit tracking...")
    habit = Habit(
        id="test1",
        name="Test Habit",
        description="A test habit",
        created_date=date.today().isoformat()
    )

    # Test completion
    points = habit.complete_today()
    assert points == 10, f"Expected 10 points, got {points}"
    assert habit.is_completed_today(), "Habit should be completed"
    assert habit.current_streak == 1, f"Expected streak 1, got {habit.current_streak}"

    # Test duplicate completion
    points2 = habit.complete_today()
    assert points2 == 0, "Should not earn points for duplicate completion"

    print("✅ Habit tracking works!")

def test_decorations():
    """Test decoration catalog."""
    print("Testing decorations...")
    catalog = get_catalog()
    assert len(catalog) > 0, "Catalog should have decorations"
    assert all(isinstance(d, Decoration) for d in catalog), "All items should be Decorations"

    # Check categories exist
    categories = {d.category for d in catalog}
    expected = {"furniture", "plants", "wall_art", "desk_items", "pets"}
    assert categories == expected, f"Expected categories {expected}, got {categories}"

    print(f"✅ Found {len(catalog)} decorations across {len(categories)} categories!")

def test_storage():
    """Test data persistence."""
    print("Testing storage...")

    # Use temp file
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.json') as f:
        temp_file = f.name

    try:
        store = DataStore(temp_file)

        # Create and save profile
        profile = UserProfile(points=100, total_completions=5)
        habit = Habit(
            id="test2",
            name="Test Habit 2",
            description="Another test",
            created_date=date.today().isoformat()
        )
        profile.habits.append(habit)
        store.save_profile(profile)

        # Load and verify
        loaded = store.load_profile()
        assert loaded.points == 100, f"Expected 100 points, got {loaded.points}"
        assert loaded.total_completions == 5, f"Expected 5 completions, got {loaded.total_completions}"
        assert len(loaded.habits) == 1, f"Expected 1 habit, got {loaded.habits}"
        assert loaded.habits[0].name == "Test Habit 2", "Habit name mismatch"

        print("✅ Storage works!")

    finally:
        if os.path.exists(temp_file):
            os.unlink(temp_file)

def test_profile():
    """Test user profile."""
    print("Testing user profile...")

    profile = UserProfile()
    assert profile.points == 0, "New profile should have 0 points"
    assert len(profile.habits) == 0, "New profile should have no habits"

    # Add habit
    habit = Habit(
        id="test3",
        name="Test Habit 3",
        description="Test",
        created_date=date.today().isoformat()
    )
    profile.habits.append(habit)

    # Complete habit
    points = habit.complete_today()
    profile.points += points
    profile.total_completions += 1

    assert profile.points == 10, f"Expected 10 points, got {profile.points}"
    assert profile.total_completions == 1, f"Expected 1 completion, got {profile.total_completions}"

    print("✅ User profile works!")

def main():
    """Run all tests."""
    print("="*50)
    print("Running Lofi Habit Tracker Tests")
    print("="*50)

    try:
        test_habit_tracking()
        test_decorations()
        test_storage()
        test_profile()

        print("\n" + "="*50)
        print("✅ All tests passed!")
        print("="*50)
        print("\n🎉 The app is ready to use! Run: python main.py")

    except AssertionError as e:
        print(f"\n❌ Test failed: {e}")
        return 1
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        return 1

    return 0

if __name__ == "__main__":
    exit(main())
