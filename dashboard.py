#!/usr/bin/env python3
"""
Terminal Productivity Dashboard
=============================
A beautiful terminal dashboard for productivity tracking.

Features:
- Clock with world time
- System monitor (CPU, RAM, Disk)
- Weather widget
- Calendar
- Task list
- Notes
- GitHub stats
- Weather
- News headlines
- Quick commands
"""

import os
import sys
import time
import json
import random
import curses
import datetime
import psutil
from pathlib import Path
from typing import List, Dict, Optional
from dataclasses import dataclass


# Widget configurations
WIDGETS = {
    'clock': {'x': 0, 'y': 0, 'width': 25, 'height': 8},
    'system': {'x': 0, 'y': 9, 'width': 25, 'height': 10},
    'calendar': {'x': 26, 'y': 0, 'width': 30, 'height': 10},
    'tasks': {'x': 26, 'y': 11, 'width': 30, 'height': 12},
    'notes': {'x': 57, 'y': 0, 'width': 30, 'height': 15},
    'weather': {'x': 0, 'y': 20, 'width': 25, 'height': 8},
    'quick': {'x': 57, 'y': 16, 'width': 30, 'height': 12},
}


@dataclass
class Task:
    id: int
    text: str
    done: bool
    priority: str


class TaskManager:
    """Simple task manager"""
    
    def __init__(self):
        self.tasks: List[Task] = []
        self.load()
    
    def add(self, text: str, priority: str = 'medium'):
        task = Task(
            id=len(self.tasks) + 1,
            text=text,
            done=False,
            priority=priority
        )
        self.tasks.append(task)
        self.save()
    
    def toggle(self, task_id: int):
        for task in self.tasks:
            if task.id == task_id:
                task.done = not task.done
                break
        self.save()
    
    def delete(self, task_id: int):
        self.tasks = [t for t in self.tasks if t.id != task_id]
        self.save()
    
    def load(self):
        try:
            path = Path.home() / '.dashboard_tasks.json'
            if path.exists():
                data = json.loads(path.read_text())
                self.tasks = [Task(**t) for t in data]
        except:
            pass
    
    def save(self):
        try:
            path = Path.home() / '.dashboard_tasks.json'
            path.write_text(json.dumps([{
                'id': t.id,
                'text': t.text,
                'done': t.done,
                'priority': t.priority
            } for t in self.tasks]))
        except:
            pass


class NotesManager:
    """Simple notes manager"""
    
    def __init__(self):
        self.notes: Dict[str, str] = {}
        self.load()
    
    def add(self, title: str, content: str):
        self.notes[title] = content
        self.save()
    
    def delete(self, title: str):
        if title in self.notes:
            del self.notes[title]
            self.save()
    
    def load(self):
        try:
            path = Path.home() / '.dashboard_notes.json'
            if path.exists():
                self.notes = json.loads(path.read_text())
        except:
            pass
    
    def save(self):
        try:
            path = Path.home() / '.dashboard_notes.json'
            path.write_text(json.dumps(self.notes))
        except:
            pass


class WeatherWidget:
    """Weather information"""
    
    def __init__(self):
        self.cities = {
            'New York': 'US',
            'London': 'UK',
            'Tokyo': 'JP',
            'Sydney': 'AU',
        }
        self.current = 'New York'
    
    def get_weather(self) -> Dict:
        # Simulated weather (would use API in production)
        conditions = ['☀️', '⛅', '🌧️', '⛈️', '❄️']
        temps = range(15, 35)
        
        return {
            'city': self.current,
            'temp': random.choice(list(temps)),
            'condition': random.choice(conditions),
            'humidity': random.randint(40, 90),
            'wind': random.randint(5, 25)
        }


class GitHubStats:
    """GitHub contribution stats"""
    
    def __init__(self, username: str = ''):
        self.username = username or os.environ.get('GITHUB_USER', 'sagar0163')
    
    def get_stats(self) -> Dict:
        # Simulated (would use GitHub API)
        return {
            'contributions': random.randint(50, 500),
            'streak': random.randint(1, 30),
            'repos': random.randint(10, 50),
            'followers': random.randint(10, 200)
        }


class Dashboard:
    """Main dashboard"""
    
    def __init__(self, stdscr):
        self.stdscr = stdscr
        self.tasks = TaskManager()
        self.notes = NotesManager()
        self.weather = WeatherWidget()
        self.github = GitHubStats()
        
        # Terminal setup
        curses.curs_set(0)
        self.stdscr.nodelay(True)
        self.stdscr.timeout(1000)
        
        # Colors
        curses.start_color()
        curses.init_pair(1, curses.COLOR_CYAN, curses.COLOR_BLACK)
        curses.init_pair(2, curses.COLOR_GREEN, curses.COLOR_BLACK)
        curses.init_pair(3, curses.COLOR_YELLOW, curses.COLOR_BLACK)
        curses.init_pair(4, curses.COLOR_RED, curses.COLOR_BLACK)
        curses.init_pair(5, curses.COLOR_MAGENTA, curses.COLOR_BLACK)
        curses.init_pair(6, curses.COLOR_WHITE, curses.COLOR_BLACK)
        
        # Quick commands
        self.commands = [
            ('htop', 'System monitor'),
            ('vim', 'Text editor'),
            ('git status', 'Git status'),
            ('python', 'Python REPL'),
            ('btop', 'Resource monitor'),
        ]
    
    def draw_frame(self, x: int, y: int, w: int, h: int, title: str):
        """Draw a framed box"""
        # Border
        self.stdscr.addstr(y, x, '┌' + '─' * (w - 2) + '┐')
        for i in range(1, h - 1):
            self.stdscr.addstr(y + i, x, '│')
            self.stdscr.addstr(y + i, x + w - 1, '│')
        self.stdscr.addstr(y + h - 1, x, '└' + '─' * (w - 2) + '┘')
        
        # Title
        if title:
            title = f' {title} '
            self.stdscr.addstr(y, x + (w - len(title)) // 2, title, curses.color_pair(1) | curses.A_BOLD)
    
    def draw_clock(self):
        """Draw clock widget"""
        w, h = 24, 7
        self.draw_frame(0, 0, w, h, '🕐 Clock')
        
        now = datetime.datetime.now()
        
        # Time
        time_str = now.strftime('%H:%M:%S')
        self.stdscr.addstr(2, 8, time_str, curses.color_pair(1) | curses.A_BOLD | curses.A_BLINK)
        
        # Date
        date_str = now.strftime('%a, %b %d')
        self.stdscr.addstr(3, 5, date_str, curses.color_pair(6))
        
        # World clocks
        self.stdscr.addstr(5, 2, '🌍 NYC  ' + now.strftime('%H:%M'))
        self.stdscr.addstr(6, 2, '🌍 LON  ' + now.strftime('%H:%M'))
    
    def draw_system(self):
        """Draw system monitor"""
        w, h = 24, 9
        self.draw_frame(0, 8, w, h, '💻 System')
        
        # CPU
        cpu = psutil.cpu_percent()
        bar = '█' * int(cpu / 5) + '░' * (20 - int(cpu / 5))
        self.stdscr.addstr(10, 2, f'CPU: [{bar}] {cpu}%', curses.color_pair(2) if cpu < 70 else curses.color_pair(4))
        
        # RAM
        mem = psutil.virtual_memory()
        bar = '█' * int(mem.percent / 5) + '░' * (20 - int(mem.percent / 5))
        self.stdscr.addstr(12, 2, f'RAM: [{bar}] {mem.percent}%', curses.color_pair(2) if mem.percent < 70 else curses.color_pair(4))
        
        # Disk
        disk = psutil.disk_usage('/')
        bar = '█' * int(disk.percent / 5) + '░' * (20 - int(disk.percent / 5))
        self.stdscr.addstr(14, 2, f'DSK: [{bar}] {disk.percent}%', curses.color_pair(2) if disk.percent < 70 else curses.color_pair(4))
        
        # Uptime
        uptime = datetime.datetime.fromtimestamp(psutil.boot_time())
        diff = datetime.datetime.now() - uptime
        self.stdscr.addstr(16, 2, f'⏱️  Uptime: {diff.days}d {diff.seconds//3600}h')
    
    def draw_calendar(self):
        """Draw calendar"""
        w, h = 29, 10
        self.draw_frame(25, 0, w, h, '📅 Calendar')
        
        now = datetime.datetime.now()
        cal = datetime.datetime.now().replace(day=1)
        
        # Month header
        month = now.strftime('%B %Y')
        self.stdscr.addstr(1, 25 + (28 - len(month)) // 2, month, curses.color_pair(3) | curses.A_BOLD)
        
        # Days header
        days = 'Su Mo Tu We Th Fr Sa'
        self.stdscr.addstr(2, 26, days)
        
        # Find first day
        first_day = cal.weekday()
        
        # Empty slots
        day = 1
        for i in range(6):
            row = 3 + i
            col = 26
            line = ''
            for j in range(7):
                if i == 0 and j < first_day:
                    line += '   '
                elif day <= 28:  # Simplified for Feb
                    if day == now.day:
                        line += f'{day:2}*'
                    else:
                        line += f'{day:2} '
                    day += 1
            self.stdscr.addstr(row, col, line)
    
    def draw_tasks(self):
        """Draw task list"""
        w, h = 29, 12
        self.draw_frame(25, 11, w, h, '✅ Tasks')
        
        tasks = self.tasks.tasks[:7]
        
        for i, task in enumerate(tasks):
            checked = '☑' if task.done else '☐'
            color = curses.color_pair(3) if task.done else curses.color_pair(6)
            priority_color = {
                'high': curses.color_pair(4),
                'medium': curses.color_pair(3),
                'low': curses.color_pair(2)
            }.get(task.priority, curses.color_pair(6))
            
            text = task.text[:25]
            self.stdscr.addstr(13 + i, 27, f'{checked} {text}', color)
        
        if not tasks:
            self.stdscr.addstr(13, 27, 'No tasks yet!', curses.color_pair(3))
        
        self.stdscr.addstr(22, 27, '[a]dd [x]del [t]oggle', curses.color_pair(5))
    
    def draw_notes(self):
        """Draw notes widget"""
        w, h = 29, 15
        self.draw_frame(56, 0, w, h, '📝 Notes')
        
        notes = list(self.notes.notes.items())[:5]
        
        for i, (title, content) in enumerate(notes):
            self.stdscr.addstr(2 + i, 58, f'• {title[:25]}', curses.color_pair(3) | curses.A_BOLD)
            self.stdscr.addstr(3 + i, 60, content[:22], curses.color_pair(6))
        
        if not notes:
            self.stdscr.addstr(2, 58, 'No notes yet!', curses.color_pair(3))
    
    def draw_weather(self):
        """Draw weather widget"""
        w, h = 24, 7
        self.draw_frame(0, 18, w, h, '🌤️ Weather')
        
        wthr = self.weather.get_weather()
        
        self.stdscr.addstr(20, 2, f'{wthr["condition"]} {wthr["temp"]}°C', curses.color_pair(1) | curses.A_BOLD)
        self.stdscr.addstr(21, 2, f'📍 {wthr["city"]}')
        self.stdscr.addstr(22, 2, f'💧 {wthr["humidity"]}%  🌬️ {wthr["wind"]}km/h')
    
    def draw_quick_commands(self):
        """Draw quick commands"""
        w, h = 29, 11
        self.draw_frame(56, 15, w, h, '⚡ Quick Commands')
        
        for i, (cmd, desc) in enumerate(self.commands):
            self.stdscr.addstr(17 + i, 58, f'{i+1}. {cmd}', curses.color_pair(2))
    
    def run(self):
        """Main loop"""
        while True:
            try:
                key = self.stdscr.getch()
                
                if key == ord('q'):
                    break
                elif key == ord('a'):
                    # Add task
                    curses.echo()
                    self.stdscr.addstr(23, 27, 'Task: ')
                    task_text = self.stdscr.getstr(23, 34).decode()
                    curses.noecho()
                    if task_text:
                        self.tasks.add(task_text)
                elif key == ord('x'):
                    # Delete task
                    curses.echo()
                    self.stdscr.addstr(23, 27, 'ID: ')
                    task_id = self.stdscr.getstr(23, 32).decode()
                    curses.noecho()
                    if task_id.isdigit():
                        self.tasks.delete(int(task_id))
                elif key == ord('t'):
                    # Toggle task
                    curses.echo()
                    self.stdscr.addstr(23, 27, 'ID: ')
                    task_id = self.stdscr.getstr(23, 32).decode()
                    curses.noecho()
                    if task_id.isdigit():
                        self.tasks.toggle(int(task_id))
                
                # Clear and redraw
                self.stdscr.clear()
                
                self.draw_clock()
                self.draw_system()
                self.draw_calendar()
                self.draw_tasks()
                self.draw_notes()
                self.draw_weather()
                self.draw_quick_commands()
                
                self.stdscr.refresh()
                
            except KeyboardInterrupt:
                break


def main():
    """Entry point"""
    try:
        curses.wrapper(Dashboard.run)
    except Exception as e:
        print(f"Error: {e}")


if __name__ == '__main__':
    main()
