# 🍅 Pomodoro Timer

A productivity timer built in Python using the `tkinter` GUI library. The app cycles through work sessions, short coffee breaks, and a long lunch break — each with a matching background image to keep you visually informed of your current session.

## Features

- Classic Pomodoro cycle: work sessions separated by short and long breaks
- Dynamic background image changes per session:
  - 🍅 **Tomato** image during work sessions
  - ☕ **Coffee** image during short breaks
  - 🏔️ **Mountain** image during lunch (long break)
- Session label updates to show current mode (Work, Coffee Break, Lunch Break)
- Checkmark tracker shows completed work sessions
- Start and Reset buttons to control the timer

## How to Run

**Requirements:** Python 3.x — no external libraries needed (`tkinter` is built-in).

```bash
python main.py
```

## Pomodoro Cycle

| Session | Duration |
|---|---|
| Work | 25 minutes |
| Coffee Break | 5 minutes |
| Lunch Break | 20 minutes (after 4 work sessions) |

## Project Structure

```
pomodoro/
│
├── main.py            # All timer logic and UI in a single script
└── images/
    ├── tomato.png     # Displayed during work sessions
    ├── coffee.png     # Displayed during coffee breaks
    └── mountain.png   # Displayed during lunch breaks
```

## About

Built as part of **Dr. Angela Yu's 100 Days of Code: The Complete Python Pro Bootcamp**, extended with custom session images for a more engaging user experience. This project covers GUI development with `tkinter`, timer logic using the `after()` method, and dynamic UI updates.
