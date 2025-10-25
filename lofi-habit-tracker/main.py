#!/usr/bin/env python3
"""Lofi Habit Tracker - Build habits and decorate your study room."""

import uuid
from datetime import date
from typing import Optional

from rich.console import Console
from rich.prompt import Prompt, Confirm
from rich.table import Table
from rich.panel import Panel
from rich.text import Text

from models import UserProfile, Habit
from storage import DataStore
from room import RoomRenderer


class LofiHabitTracker:
    """Main application class."""

    def __init__(self):
        self.console = Console()
        self.store = DataStore()
        self.profile = self.store.load_profile()
        self.renderer = RoomRenderer(self.console)

    def run(self):
        """Main application loop."""
        # Show welcome for new users
        if not self.profile.habits and self.profile.total_completions == 0:
            self.renderer.show_welcome_message()
            input("\nPress Enter to continue...")

        while True:
            self.console.clear()
            self.show_main_menu()

            choice = Prompt.ask(
                "\n[cyan]Choose an option[/cyan]",
                choices=["1", "2", "3", "4", "5", "6", "7", "q"],
                default="1"
            )

            if choice == "q":
                self.console.print("\n[yellow]Thanks for using Lofi Habit Tracker! Keep building those habits! ✨[/yellow]")
                break
            elif choice == "1":
                self.view_room()
            elif choice == "2":
                self.check_in_habits()
            elif choice == "3":
                self.manage_habits()
            elif choice == "4":
                self.shop_decorations()
            elif choice == "5":
                self.manage_decorations()
            elif choice == "6":
                self.view_stats()
            elif choice == "7":
                self.view_help()

    def show_main_menu(self):
        """Display main menu."""
        menu = Text()
        menu.append("╔════════════════════════════════════════╗\n", style="cyan")
        menu.append("║   ", style="cyan")
        menu.append("🎵 LOFI HABIT TRACKER 🎵", style="bold magenta")
        menu.append("   ║\n", style="cyan")
        menu.append("╚════════════════════════════════════════╝\n", style="cyan")

        self.console.print(menu)

        # Quick stats
        stats = f"💰 [yellow]{self.profile.points}[/yellow] points  |  "
        stats += f"✅ [green]{self.profile.total_completions}[/green] check-ins  |  "
        stats += f"📝 [blue]{len(self.profile.habits)}[/blue] habits"
        self.console.print(stats + "\n")

        # Menu options
        self.console.print("[bold]1.[/bold] 🏠 View Room")
        self.console.print("[bold]2.[/bold] ✅ Check-in Habits (Daily)")
        self.console.print("[bold]3.[/bold] 📝 Manage Habits")
        self.console.print("[bold]4.[/bold] 🛍️  Shop Decorations")
        self.console.print("[bold]5.[/bold] 🎨 Manage Room Decorations")
        self.console.print("[bold]6.[/bold] 📊 View Stats")
        self.console.print("[bold]7.[/bold] ❓ Help")
        self.console.print("[bold]q.[/bold] 🚪 Exit")

    def view_room(self):
        """Display the user's room."""
        self.console.clear()
        self.renderer.render_room(self.profile)
        input("\nPress Enter to continue...")

    def check_in_habits(self):
        """Check in on today's habits."""
        self.console.clear()
        self.console.print(Panel("[bold cyan]Daily Habit Check-in[/bold cyan]", border_style="cyan"))

        if not self.profile.habits:
            self.console.print("\n[yellow]You don't have any habits yet! Add some in the Manage Habits menu.[/yellow]")
            input("\nPress Enter to continue...")
            return

        # Show habits
        table = Table(title="Today's Habits", show_header=True)
        table.add_column("#", style="cyan", width=3)
        table.add_column("Habit", style="bold")
        table.add_column("Status", justify="center")
        table.add_column("Streak", justify="center")

        for idx, habit in enumerate(self.profile.habits, 1):
            status = "✅ Done" if habit.is_completed_today() else "⭕ Todo"
            status_style = "green" if habit.is_completed_today() else "yellow"
            table.add_row(
                str(idx),
                habit.name,
                f"[{status_style}]{status}[/{status_style}]",
                f"🔥 {habit.current_streak}"
            )

        self.console.print(table)

        # Check-in interface
        self.console.print("\n[cyan]Enter habit numbers to check-in (comma-separated) or 'all' for all incomplete:[/cyan]")
        choice = Prompt.ask("Choice", default="")

        if not choice:
            return

        if choice.lower() == "all":
            indices = [i for i, h in enumerate(self.profile.habits) if not h.is_completed_today()]
        else:
            try:
                indices = [int(x.strip()) - 1 for x in choice.split(",")]
            except ValueError:
                self.console.print("[red]Invalid input![/red]")
                input("\nPress Enter to continue...")
                return

        total_points = 0
        for idx in indices:
            if 0 <= idx < len(self.profile.habits):
                habit = self.profile.habits[idx]
                points = habit.complete_today()
                if points > 0:
                    total_points += points
                    self.console.print(f"[green]✅ Checked in '{habit.name}' - Earned {points} points![/green]")

        if total_points > 0:
            self.profile.points += total_points
            self.profile.total_completions += len([i for i in indices if 0 <= i < len(self.profile.habits)])
            self.store.save_profile(self.profile)
            self.console.print(f"\n[bold yellow]🎉 Total earned: {total_points} points![/bold yellow]")

        input("\nPress Enter to continue...")

    def manage_habits(self):
        """Manage (add/delete) habits."""
        while True:
            self.console.clear()
            self.console.print(Panel("[bold cyan]Manage Habits[/bold cyan]", border_style="cyan"))

            if self.profile.habits:
                table = Table(show_header=True)
                table.add_column("#", style="cyan", width=3)
                table.add_column("Habit", style="bold")
                table.add_column("Description")
                table.add_column("Current Streak", justify="center")
                table.add_column("Best Streak", justify="center")

                for idx, habit in enumerate(self.profile.habits, 1):
                    table.add_row(
                        str(idx),
                        habit.name,
                        habit.description,
                        f"🔥 {habit.current_streak}",
                        f"⭐ {habit.longest_streak}"
                    )

                self.console.print(table)
            else:
                self.console.print("\n[yellow]No habits yet. Add your first one![/yellow]")

            self.console.print("\n[bold]1.[/bold] Add New Habit")
            self.console.print("[bold]2.[/bold] Delete Habit")
            self.console.print("[bold]b.[/bold] Back to Main Menu")

            choice = Prompt.ask("Choice", choices=["1", "2", "b"], default="b")

            if choice == "b":
                break
            elif choice == "1":
                self.add_habit()
            elif choice == "2":
                self.delete_habit()

    def add_habit(self):
        """Add a new habit."""
        self.console.print("\n[bold cyan]Add New Habit[/bold cyan]")
        name = Prompt.ask("Habit name")
        if not name:
            return

        description = Prompt.ask("Description (optional)", default="")

        habit = Habit(
            id=str(uuid.uuid4()),
            name=name,
            description=description,
            created_date=date.today().isoformat()
        )

        self.profile.habits.append(habit)
        self.store.save_profile(self.profile)
        self.console.print(f"[green]✅ Added habit: {name}[/green]")
        input("\nPress Enter to continue...")

    def delete_habit(self):
        """Delete a habit."""
        if not self.profile.habits:
            return

        habit_num = Prompt.ask("Enter habit number to delete", default="")
        if not habit_num:
            return

        try:
            idx = int(habit_num) - 1
            if 0 <= idx < len(self.profile.habits):
                habit = self.profile.habits[idx]
                if Confirm.ask(f"Delete '{habit.name}'?", default=False):
                    self.profile.habits.pop(idx)
                    self.store.save_profile(self.profile)
                    self.console.print("[green]✅ Habit deleted[/green]")
        except ValueError:
            self.console.print("[red]Invalid input![/red]")

        input("\nPress Enter to continue...")

    def shop_decorations(self):
        """Shop for decorations."""
        while True:
            self.console.clear()
            self.console.print(Panel(f"[bold cyan]Decoration Shop[/bold cyan] | 💰 {self.profile.points} points", border_style="cyan"))

            # Group by category
            categories = {}
            for dec in self.profile.decorations:
                if not dec.unlocked:
                    if dec.category not in categories:
                        categories[dec.category] = []
                    categories[dec.category].append(dec)

            if not any(categories.values()):
                self.console.print("\n[green]🎉 You've unlocked all decorations![/green]")
                input("\nPress Enter to continue...")
                break

            # Display by category
            idx = 1
            decoration_list = []
            for category, items in sorted(categories.items()):
                self.console.print(f"\n[bold yellow]{category.replace('_', ' ').title()}[/bold yellow]")
                table = Table(show_header=True, box=None)
                table.add_column("#", style="cyan", width=3)
                table.add_column("Item")
                table.add_column("Cost", justify="right")

                for dec in items:
                    decoration_list.append(dec)
                    affordable = "green" if self.profile.points >= dec.cost else "red"
                    table.add_row(
                        str(idx),
                        f"{dec.emoji} {dec.name} - {dec.description}",
                        f"[{affordable}]{dec.cost} pts[/{affordable}]"
                    )
                    idx += 1

                self.console.print(table)

            choice = Prompt.ask("\nEnter number to buy (or 'b' for back)", default="b")

            if choice.lower() == "b":
                break

            try:
                idx = int(choice) - 1
                if 0 <= idx < len(decoration_list):
                    dec = decoration_list[idx]
                    if self.profile.points >= dec.cost:
                        if Confirm.ask(f"Buy {dec.name} for {dec.cost} points?", default=True):
                            self.profile.points -= dec.cost
                            dec.unlocked = True
                            dec.placed = True  # Auto-place
                            self.store.save_profile(self.profile)
                            self.console.print(f"[green]✅ Unlocked {dec.name}! It's been added to your room.[/green]")
                            input("\nPress Enter to continue...")
                    else:
                        self.console.print(f"[red]Not enough points! Need {dec.cost - self.profile.points} more.[/red]")
                        input("\nPress Enter to continue...")
            except ValueError:
                pass

    def manage_decorations(self):
        """Manage room decorations (place/remove)."""
        while True:
            self.console.clear()
            self.console.print(Panel("[bold cyan]Manage Room Decorations[/bold cyan]", border_style="cyan"))

            unlocked = [d for d in self.profile.decorations if d.unlocked]

            if not unlocked:
                self.console.print("\n[yellow]No decorations unlocked yet! Visit the shop to buy some.[/yellow]")
                input("\nPress Enter to continue...")
                break

            table = Table(show_header=True)
            table.add_column("#", style="cyan", width=3)
            table.add_column("Decoration")
            table.add_column("Status", justify="center")

            for idx, dec in enumerate(unlocked, 1):
                status = "✅ Placed" if dec.placed else "📦 Stored"
                table.add_row(str(idx), f"{dec.emoji} {dec.name}", status)

            self.console.print(table)

            self.console.print("\n[bold]1.[/bold] Toggle Decoration")
            self.console.print("[bold]b.[/bold] Back")

            choice = Prompt.ask("Choice", default="b")

            if choice.lower() == "b":
                break
            elif choice == "1":
                num = Prompt.ask("Enter decoration number", default="")
                try:
                    idx = int(num) - 1
                    if 0 <= idx < len(unlocked):
                        unlocked[idx].placed = not unlocked[idx].placed
                        self.store.save_profile(self.profile)
                        status = "placed in" if unlocked[idx].placed else "removed from"
                        self.console.print(f"[green]✅ {unlocked[idx].name} {status} room[/green]")
                        input("\nPress Enter to continue...")
                except ValueError:
                    pass

    def view_stats(self):
        """View detailed statistics."""
        self.console.clear()
        self.console.print(Panel("[bold cyan]Your Statistics[/bold cyan]", border_style="cyan"))

        # Overall stats
        self.console.print("\n[bold yellow]Overall Progress[/bold yellow]")
        self.console.print(f"💰 Total Points Earned: [yellow]{self.profile.points + sum(d.cost for d in self.profile.decorations if d.unlocked)}[/yellow]")
        self.console.print(f"💰 Current Points: [yellow]{self.profile.points}[/yellow]")
        self.console.print(f"✅ Total Check-ins: [green]{self.profile.total_completions}[/green]")
        self.console.print(f"📝 Active Habits: [blue]{len(self.profile.habits)}[/blue]")

        # Decoration stats
        unlocked = sum(1 for d in self.profile.decorations if d.unlocked)
        placed = sum(1 for d in self.profile.decorations if d.placed)
        total = len(self.profile.decorations)

        self.console.print(f"\n[bold yellow]Room Progress[/bold yellow]")
        self.console.print(f"🎨 Decorations Unlocked: [magenta]{unlocked}/{total}[/magenta]")
        self.console.print(f"🏠 Decorations Placed: [magenta]{placed}/{unlocked}[/magenta]")

        # Habit details
        if self.profile.habits:
            self.console.print(f"\n[bold yellow]Habit Details[/bold yellow]")
            table = Table(show_header=True)
            table.add_column("Habit", style="bold")
            table.add_column("Current Streak", justify="center")
            table.add_column("Best Streak", justify="center")
            table.add_column("Total Completions", justify="center")

            for habit in self.profile.habits:
                table.add_row(
                    habit.name,
                    f"🔥 {habit.current_streak}",
                    f"⭐ {habit.longest_streak}",
                    str(len(habit.completion_dates))
                )

            self.console.print(table)

        input("\nPress Enter to continue...")

    def view_help(self):
        """Show help information."""
        self.console.clear()
        help_text = """
[bold cyan]How to Use Lofi Habit Tracker[/bold cyan]

[yellow]Building Habits:[/yellow]
• Create habits you want to track in the "Manage Habits" menu
• Check in daily to maintain your streak
• Each completion earns points (10 base + up to 50 streak bonus)
• The longer your streak, the more points you earn!

[yellow]Decorating Your Room:[/yellow]
• Spend points in the Shop to unlock decorations
• Decorations are automatically placed when purchased
• Toggle decorations on/off in "Manage Room Decorations"
• Watch your empty room transform into a cozy lofi study space

[yellow]Categories:[/yellow]
• 🪑 Furniture - Big items like desk, bookshelf, window
• 🌱 Plants - Add some greenery to your space
• 🖼️  Wall Art - Posters, clocks, and moon lights
• 📓 Desk Items - Coffee, laptop, headphones, books
• 🐱 Pets - Special companions for your room

[yellow]Tips:[/yellow]
• Check in daily to maximize your streak bonuses
• Start with cheaper desk items to personalize quickly
• Save up for special items like the cat or window
• Consistency is key - even one check-in keeps your streak alive!

[green]Happy habit building! 🎵[/green]
        """
        self.console.print(Panel(help_text, border_style="cyan"))
        input("\nPress Enter to continue...")


def main():
    """Entry point."""
    try:
        app = LofiHabitTracker()
        app.run()
    except KeyboardInterrupt:
        console = Console()
        console.print("\n\n[yellow]Goodbye! ✨[/yellow]")


if __name__ == "__main__":
    main()
