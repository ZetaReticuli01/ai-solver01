import keyboard
from .core import solve_screen, reset_state

def run():
    print("🚀 AI Solver CLI")
    print("Alt + F1 → Capture & Solve")
    print("Alt + F2 → Stop / Reset")
    print("Press Ctrl+C to exit")

    keyboard.add_hotkey("alt+f1", solve_screen)
    keyboard.add_hotkey("alt+f2", reset_state)

    keyboard.wait()
    