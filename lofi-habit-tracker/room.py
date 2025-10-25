"""Room visualization with lofi aesthetic."""

from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich.layout import Layout
from models import UserProfile


class RoomRenderer:
    """Renders the user's lofi study room."""

    def __init__(self, console: Console):
        self.console = console

    def render_room(self, profile: UserProfile):
        """Render the room with placed decorations."""
        placed = [d for d in profile.decorations if d.placed]

        # Build room ASCII art
        room_art = self._build_room_art(placed)

        # Create stats text
        stats = self._build_stats(profile)

        # Create panel
        panel = Panel(
            room_art + "\n\n" + stats,
            title="[bold cyan]Your Lofi Study Room[/bold cyan]",
            border_style="cyan",
            padding=(1, 2)
        )

        self.console.print(panel)

    def _build_room_art(self, placed_decorations) -> str:
        """Build ASCII art representation of the room."""
        # Create a grid-based room
        lines = []

        # Top of room
        lines.append("╔════════════════════════════════════════════════════════╗")

        # Get decoration emojis by category
        wall_items = [d for d in placed_decorations if d.category == "wall_art"]
        furniture = [d for d in placed_decorations if d.category == "furniture"]
        plants = [d for d in placed_decorations if d.category == "plants"]
        desk_items = [d for d in placed_decorations if d.category == "desk_items"]
        pets = [d for d in placed_decorations if d.category == "pets"]

        # Wall decorations line
        wall_line = "║  "
        if wall_items:
            wall_line += "  ".join([d.emoji for d in wall_items[:5]])
        wall_line += " " * (52 - len(wall_line))
        wall_line += "║"
        lines.append(wall_line)
        lines.append("║" + " " * 54 + "║")

        # Window or space
        if any(d.id == "window" for d in furniture):
            lines.append("║             🪟  [  City View  ]  🪟                    ║")
        else:
            lines.append("║                                                        ║")

        lines.append("║" + " " * 54 + "║")

        # Bookshelf area
        if any(d.id == "bookshelf" for d in furniture):
            lines.append("║  📚                                                    ║")
            lines.append("║  ║║║                                                   ║")
        else:
            lines.append("║                                                        ║")
            lines.append("║                                                        ║")

        # Plants on floor/side
        plant_line = "║  "
        if plants:
            plant_line += "  ".join([p.emoji for p in plants])
        plant_line += " " * (52 - len(plant_line))
        plant_line += "║"
        lines.append(plant_line)

        lines.append("║" + " " * 54 + "║")

        # Desk area
        if any(d.id == "desk" for d in furniture):
            # Desk with items on it
            desk_line = "║              ┌─────────────────────┐                  ║"
            lines.append(desk_line)

            # Items on desk
            item_line = "║              │  "
            if desk_items:
                item_line += " ".join([d.emoji for d in desk_items[:6]])
            item_line += " " * (36 - len(item_line))
            item_line += "│                  ║"
            lines.append(item_line)

            # Desk surface
            lines.append("║              └─────────────────────┘                  ║")

            # Pet on desk
            if pets:
                pet_line = "║                        " + pets[0].emoji + "                             ║"
                lines.append(pet_line)
        else:
            # Empty floor space
            lines.append("║                                                        ║")
            lines.append("║                   [Empty Room]                        ║")
            lines.append("║                                                        ║")
            lines.append("║            Track habits to unlock decorations!        ║")

        lines.append("║" + " " * 54 + "║")

        # Floor items (vinyl, lamp, etc.)
        floor_line = "║    "
        floor_items = [d for d in furniture if d.id in ["lamp", "vinyl"]]
        if floor_items:
            floor_line += "    ".join([d.emoji for d in floor_items])
        floor_line += " " * (52 - len(floor_line))
        floor_line += "║"
        lines.append(floor_line)

        # Bottom of room
        lines.append("╚════════════════════════════════════════════════════════╝")

        return "\n".join(lines)

    def _build_stats(self, profile: UserProfile) -> str:
        """Build stats display."""
        placed_count = sum(1 for d in profile.decorations if d.placed)
        unlocked_count = sum(1 for d in profile.decorations if d.unlocked)

        stats_text = Text()
        stats_text.append("💰 Points: ", style="bold yellow")
        stats_text.append(f"{profile.points}\n", style="yellow")
        stats_text.append("✅ Total Check-ins: ", style="bold green")
        stats_text.append(f"{profile.total_completions}\n", style="green")
        stats_text.append("🎨 Decorations: ", style="bold magenta")
        stats_text.append(f"{placed_count} placed, {unlocked_count} unlocked", style="magenta")

        return stats_text.plain

    def show_welcome_message(self):
        """Show welcome message for new users."""
        welcome = """
[bold cyan]Welcome to Lofi Habit Tracker![/bold cyan]

You're starting with an empty study room. As you build habits and maintain
streaks, you'll earn points to unlock cozy decorations inspired by lofi girl.

[yellow]How it works:[/yellow]
• Create habits you want to track
• Check in daily to build streaks
• Earn points for each completion (+ streak bonuses!)
• Spend points to unlock decorations
• Place decorations to customize your room

[green]Start by adding your first habit![/green]
        """
        self.console.print(Panel(welcome, border_style="cyan"))
