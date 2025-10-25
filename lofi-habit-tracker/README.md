# 🎵 Lofi Habit Tracker

A terminal-based habit tracking app inspired by Focus Friend by Hank Green, with a cozy lofi girl aesthetic. Start with an empty study room and watch it transform as you build consistent habits!

## ✨ Features

- **Habit Tracking**: Create and track daily habits
- **Streak System**: Build streaks to earn bonus points
- **Progressive Room**: Start with an empty room that fills with decorations
- **Lofi Aesthetic**: Cozy study room inspired by lofi girl streams
- **Unlockable Decorations**: 20+ items including plants, furniture, desk items, and a sleepy cat
- **Points System**: Earn 10 base points + up to 50 bonus points per check-in based on streak
- **Data Persistence**: Your progress is automatically saved

## 🚀 Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the app:
```bash
python main.py
```

Or make it executable:
```bash
chmod +x main.py
./main.py
```

## 🎮 How to Play

### Getting Started
1. **Add Habits**: Create habits you want to track (e.g., "Drink water", "Exercise", "Read")
2. **Check In Daily**: Complete your habits each day to build streaks
3. **Earn Points**: Get 10 base points + streak bonuses (up to 50 extra!)
4. **Buy Decorations**: Spend points in the shop to unlock room decorations
5. **Watch Your Room Grow**: Your empty room transforms into a cozy lofi study space

### Menu Options

- **🏠 View Room**: See your personalized study room
- **✅ Check-in Habits**: Mark today's habits as complete
- **📝 Manage Habits**: Add or remove habits
- **🛍️ Shop Decorations**: Buy new decorations with points
- **🎨 Manage Decorations**: Toggle decorations on/off in your room
- **📊 View Stats**: See detailed statistics
- **❓ Help**: View in-app help

### Decoration Categories

- **🪑 Furniture**: Desk, bookshelf, window, lamp, vinyl player (40-100 pts)
- **🌱 Plants**: Succulent, monstera, bonsai (20-60 pts)
- **🖼️ Wall Art**: Music poster, art print, clock, moon light (25-45 pts)
- **📓 Desk Items**: Coffee, notebook, headphones, laptop, candle (10-50 pts)
- **🐱 Pets**: Sleepy cat companion (100 pts)

## 💡 Tips

- **Consistency is key**: Even checking in once keeps your streak alive
- **Start small**: Begin with affordable desk items to personalize quickly
- **Build streaks**: Higher streaks = more points = faster progress
- **Save for special items**: The cat and window are worth saving for!
- **Mix categories**: Combine furniture, plants, and decorations for the best aesthetic

## 📊 Points System

- **Base points**: 10 points per habit completion
- **Streak bonus**: +2 points per day in streak (max +50)
- **Example**: A 25-day streak earns 60 points per check-in!

## 💾 Data Storage

Your progress is automatically saved to `~/.lofi-habit-tracker/lofi_habits_data.json`

## 🎨 Aesthetic

Inspired by the popular "lofi girl" YouTube streams, featuring:
- Cozy study room atmosphere
- Minimalist design
- Warm, productive vibes
- Personal touches that make the space your own

## 🛠️ Technical Details

- **Language**: Python 3.7+
- **UI Library**: Rich (for beautiful terminal rendering)
- **Data Format**: JSON
- **Architecture**: Clean separation of models, storage, rendering, and UI

## 📝 License

MIT License - Feel free to modify and share!

## 🙏 Inspiration

- **Focus Friend** by Hank Green - The habit tracking mechanics
- **Lofi Girl** - The aesthetic and vibe
- The power of habit tracking and consistent progress

---

Built with ❤️ for people who love habits, productivity, and cozy vibes

*Now go build some habits and decorate your room! 🎵✨*
