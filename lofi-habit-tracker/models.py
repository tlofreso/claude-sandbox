"""Data models for the Lofi Habit Tracker."""

from dataclasses import dataclass, field
from datetime import datetime, date
from typing import List, Dict


@dataclass
class Habit:
    """Represents a habit to track."""
    id: str
    name: str
    description: str
    created_date: str
    completion_dates: List[str] = field(default_factory=list)
    current_streak: int = 0
    longest_streak: int = 0

    def is_completed_today(self) -> bool:
        """Check if habit was completed today."""
        today = date.today().isoformat()
        return today in self.completion_dates

    def complete_today(self) -> int:
        """Mark habit as completed today. Returns points earned."""
        today = date.today().isoformat()
        if today not in self.completion_dates:
            self.completion_dates.append(today)
            self._update_streak()
            # Base points + streak bonus (bonus starts at streak 2)
            streak_bonus = max(0, (self.current_streak - 1) * 2)
            return 10 + min(streak_bonus, 50)
        return 0

    def _update_streak(self):
        """Update current and longest streaks."""
        if not self.completion_dates:
            self.current_streak = 0
            return

        # Sort dates
        sorted_dates = sorted([date.fromisoformat(d) for d in self.completion_dates])

        # Calculate current streak
        streak = 1
        today = date.today()

        # Check if completed today or yesterday
        if sorted_dates[-1] < today:
            days_since = (today - sorted_dates[-1]).days
            if days_since > 1:
                self.current_streak = 0
                return

        # Count consecutive days backwards
        for i in range(len(sorted_dates) - 1, 0, -1):
            diff = (sorted_dates[i] - sorted_dates[i-1]).days
            if diff == 1:
                streak += 1
            elif diff > 1:
                break

        self.current_streak = streak
        self.longest_streak = max(self.longest_streak, self.current_streak)

    def to_dict(self) -> Dict:
        """Convert to dictionary for JSON serialization."""
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'created_date': self.created_date,
            'completion_dates': self.completion_dates,
            'current_streak': self.current_streak,
            'longest_streak': self.longest_streak
        }

    @staticmethod
    def from_dict(data: Dict) -> 'Habit':
        """Create Habit from dictionary."""
        return Habit(**data)


@dataclass
class Decoration:
    """Represents a decoration that can be placed in the room."""
    id: str
    name: str
    description: str
    cost: int
    category: str  # furniture, plants, wall_art, desk_items, pets
    emoji: str
    unlocked: bool = False
    placed: bool = False

    def to_dict(self) -> Dict:
        """Convert to dictionary for JSON serialization."""
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'cost': self.cost,
            'category': self.category,
            'emoji': self.emoji,
            'unlocked': self.unlocked,
            'placed': self.placed
        }

    @staticmethod
    def from_dict(data: Dict) -> 'Decoration':
        """Create Decoration from dictionary."""
        return Decoration(**data)


@dataclass
class UserProfile:
    """User's profile and progress."""
    points: int = 0
    total_completions: int = 0
    habits: List[Habit] = field(default_factory=list)
    decorations: List[Decoration] = field(default_factory=list)

    def to_dict(self) -> Dict:
        """Convert to dictionary for JSON serialization."""
        return {
            'points': self.points,
            'total_completions': self.total_completions,
            'habits': [h.to_dict() for h in self.habits],
            'decorations': [d.to_dict() for d in self.decorations]
        }

    @staticmethod
    def from_dict(data: Dict) -> 'UserProfile':
        """Create UserProfile from dictionary."""
        return UserProfile(
            points=data.get('points', 0),
            total_completions=data.get('total_completions', 0),
            habits=[Habit.from_dict(h) for h in data.get('habits', [])],
            decorations=[Decoration.from_dict(d) for d in data.get('decorations', [])]
        )
