# 🎵 Lofi Habit Tracker - Demo

## What You'll See

### Starting Out: Empty Room
When you first start the app, you'll see an empty room:

```
╔════════════════════════════════════════════════════════╗
║                                                        ║
║                                                        ║
║                                                        ║
║                                                        ║
║                                                        ║
║                                                        ║
║                                                        ║
║                                                        ║
║                   [Empty Room]                        ║
║                                                        ║
║            Track habits to unlock decorations!        ║
║                                                        ║
║                                                        ║
╚════════════════════════════════════════════════════════╝

💰 Points: 0
✅ Total Check-ins: 0
🎨 Decorations: 0 placed, 0 unlocked
```

### After Progress: Cozy Study Room
After tracking habits and unlocking decorations, your room comes alive:

```
╔════════════════════════════════════════════════════════╗
║  🎵  🖼️  🕐  🌙                                         ║
║                                                        ║
║             🪟  [  City View  ]  🪟                    ║
║                                                        ║
║  📚                                                    ║
║  ║║║                                                   ║
║  🌵  🪴  🌳                                             ║
║                                                        ║
║              ┌─────────────────────┐                  ║
║              │  ☕ 📓 🎧 ✏️ 💻 🕯️  │                  ║
║              └─────────────────────┘                  ║
║                        🐱                             ║
║                                                        ║
║    💡    📻                                            ║
╚════════════════════════════════════════════════════════╝

💰 Points: 45
✅ Total Check-ins: 28
🎨 Decorations: 15 placed, 15 unlocked
```

## Example Usage Flow

### 1. Add Your First Habit
```
Habit name: Morning Exercise
Description (optional): 30 minutes of exercise
✅ Added habit: Morning Exercise
```

### 2. Daily Check-in
```
Today's Habits
┌───┬──────────────────┬──────────┬────────┐
│ # │ Habit            │ Status   │ Streak │
├───┼──────────────────┼──────────┼────────┤
│ 1 │ Morning Exercise │ ⭕ Todo  │ 🔥 0   │
│ 2 │ Read a Book      │ ⭕ Todo  │ 🔥 2   │
│ 3 │ Drink Water      │ ✅ Done  │ 🔥 5   │
└───┴──────────────────┴──────────┴────────┘

Enter habit numbers to check-in: 1,2
✅ Checked in 'Morning Exercise' - Earned 10 points!
✅ Checked in 'Read a Book' - Earned 14 points!

🎉 Total earned: 24 points!
```

### 3. Shopping for Decorations
```
Decoration Shop | 💰 35 points

Desk Items
┌───┬────────────────────────────────────────┬──────────┐
│ # │ Item                                   │     Cost │
├───┼────────────────────────────────────────┼──────────┤
│ 1 │ ☕ Coffee Mug - A warm cup of coffee   │ 10 pts   │
│ 2 │ 📓 Notebook - For jotting down thoughts│ 15 pts   │
│ 3 │ 🎧 Headphones - For listening to lofi  │ 30 pts   │
└───┴────────────────────────────────────────┴──────────┘

Enter number to buy: 1
Buy Coffee Mug for 10 points? (Y/n): Y
✅ Unlocked Coffee Mug! It's been added to your room.
```

### 4. View Your Stats
```
Your Statistics

Overall Progress
💰 Total Points Earned: 180
💰 Current Points: 45
✅ Total Check-ins: 28
📝 Active Habits: 3

Room Progress
🎨 Decorations Unlocked: 8/21
🏠 Decorations Placed: 8/8

Habit Details
┌──────────────────┬────────────────┬──────────────┬───────────────────┐
│ Habit            │ Current Streak │ Best Streak  │ Total Completions │
├──────────────────┼────────────────┼──────────────┼───────────────────┤
│ Morning Exercise │ 🔥 7           │ ⭐ 7         │ 10                │
│ Read a Book      │ 🔥 5           │ ⭐ 5         │ 9                 │
│ Drink Water      │ 🔥 12          │ ⭐ 12        │ 14                │
└──────────────────┴────────────────┴──────────────┴───────────────────┘
```

## Points Progression Example

| Day | Streak | Points Per Check-in | Total Points |
|-----|--------|---------------------|--------------|
| 1   | 1      | 10                  | 10           |
| 2   | 2      | 12                  | 22           |
| 3   | 3      | 14                  | 36           |
| 5   | 5      | 18                  | 72           |
| 7   | 7      | 22                  | 112          |
| 10  | 10     | 28                  | 196          |
| 20  | 20     | 48                  | 508          |
| 26+ | 26+    | 60 (max)            | Growing!     |

## Decoration Strategy

### Budget Path (Quick Progress)
1. Coffee Mug (10 pts) - First decoration!
2. Pencil Holder (12 pts) - Add to desk
3. Notebook (15 pts) - Build your desk
4. Candle (18 pts) - Cozy vibes
5. Succulent (20 pts) - First plant!

### Balanced Path
1. Start with 2-3 cheap desk items
2. Save for a furniture piece (Desk 50 pts or Lamp 40 pts)
3. Add plants (20-60 pts each)
4. Collect wall art (25-45 pts)
5. Save for special items (Cat 100 pts, Window 100 pts)

### Completionist Path
Unlock everything! Total cost: ~1000 points
- Consistent daily check-ins for 30-40 days
- Multiple habits for faster progress
- Maintain streaks for bonus points

## Tips for Success

1. **Start Small**: Create 2-3 realistic daily habits
2. **Check In Daily**: Build those streaks for maximum points
3. **Quick Wins**: Buy cheap items first to see progress
4. **Stay Consistent**: Even one check-in keeps streaks alive
5. **Watch It Grow**: Your room transforms with every purchase!

---

Ready to start? Run `python main.py` and begin your journey! 🎵✨
