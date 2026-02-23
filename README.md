# Terminal Productivity Dashboard 🎯

A beautiful terminal dashboard for tracking productivity, tasks, notes, and system metrics.

## Features

- ⏰ **World Clock** - Multiple time zones
- 💻 **System Monitor** - CPU, RAM, Disk usage
- 📅 **Calendar** - Current month view
- ✅ **Task List** - Add, toggle, delete tasks
- 📝 **Notes** - Quick note taking
- 🌤️ **Weather** - Current conditions
- ⚡ **Quick Commands** - Fast access to commands

## Installation

```bash
# Install dependencies
pip install psutil

# Run
python3 dashboard.py
```

## Controls

| Key | Action |
|-----|--------|
| `a` | Add task |
| `x` | Delete task |
| `t` | Toggle task |
| `q` | Quit |

## Screenshots

```
┌─────────────────────────────────────────────────────────────────────────┐
│ 🕐 Clock                    │ 📅 Calendar              │ 📝 Notes     │
│   14:35:42                 │    February 2026          │ • Meeting    │
│   Tue, Feb 24             │ Su Mo Tu We Th Fr Sa     │ • Code       │
│ 🌍 NYC  04:35             │       1  2  3  4  5  6    │ • Review     │
│ 🌍 LON  09:35             │  7  8  9 10 11 12 13     │              │
└───────────────────────────┴──────────────────────────┴───────────────┘
┌──────────────────┐ ┌──────────────────┐ ┌──────────────────────────────┐
│ 💻 System        │ │ ✅ Tasks         │ │ ⚡ Quick Commands           │
│ CPU: [████░░] 80%│ │ ☑ Task 1        │ │ 1. htop                    │
│ RAM: [███░░░] 60%│ │ ☐ Task 2        │ │ 2. vim                     │
│ DSK: [██░░░░] 40%│ │ ☐ Task 3        │ │ 3. git status              │
│ ⏱ Uptime: 2d 5h │ │                  │ │ 4. python                  │
└──────────────────┘ └──────────────────┘ └──────────────────────────────┘
```

## Requirements

- Python 3.6+
- psutil (`pip install psutil`)
- Terminal with ANSI support

## Files

```
terminal-dashboard/
├── dashboard.py    # Main application
├── README.md      # This file
└── .gitignore
```

## Data Storage

Tasks and notes are stored in:
- `~/.dashboard_tasks.json`
- `~/.dashboard_notes.json`

## License

MIT License

## Author

Created by Sagar Jadhav
