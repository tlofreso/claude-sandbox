"""Data persistence layer."""

import json
import os
from pathlib import Path
from models import UserProfile
from decorations import get_catalog


class DataStore:
    """Handles saving and loading user data."""

    def __init__(self, data_file: str = "lofi_habits_data.json"):
        """Initialize data store."""
        self.data_file = Path.home() / ".lofi-habit-tracker" / data_file
        self.data_file.parent.mkdir(parents=True, exist_ok=True)

    def load_profile(self) -> UserProfile:
        """Load user profile from disk."""
        if not self.data_file.exists():
            # First time user - create profile with catalog
            profile = UserProfile(decorations=get_catalog())
            self.save_profile(profile)
            return profile

        try:
            with open(self.data_file, 'r') as f:
                data = json.load(f)
                profile = UserProfile.from_dict(data)

                # Update catalog if new items were added
                self._update_catalog(profile)

                return profile
        except (json.JSONDecodeError, KeyError) as e:
            print(f"Error loading data: {e}. Starting fresh.")
            profile = UserProfile(decorations=get_catalog())
            self.save_profile(profile)
            return profile

    def save_profile(self, profile: UserProfile):
        """Save user profile to disk."""
        try:
            with open(self.data_file, 'w') as f:
                json.dump(profile.to_dict(), f, indent=2)
        except Exception as e:
            print(f"Error saving data: {e}")

    def _update_catalog(self, profile: UserProfile):
        """Add new decorations from catalog if they don't exist."""
        existing_ids = {d.id for d in profile.decorations}
        catalog = get_catalog()

        for decoration in catalog:
            if decoration.id not in existing_ids:
                profile.decorations.append(decoration)
