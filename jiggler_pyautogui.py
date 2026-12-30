import sys
import time
import pyautogui

pyautogui.FAILSAFE = False

DEFAULT_INTERVAL = 10
NUDGE_PIXELS = 5

try:
    interval = int(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_INTERVAL
except ValueError:
    print(f"Invalid interval '{sys.argv[1]}', using default {DEFAULT_INTERVAL}s.")
    interval = DEFAULT_INTERVAL

print(f"PyAutoGUI jiggler active (every {interval}s). Press Ctrl+C to stop.")

try:
    while True:
        time.sleep(interval)
        pyautogui.moveRel(NUDGE_PIXELS, 0, duration=0.1)
        pyautogui.moveRel(-NUDGE_PIXELS, 0, duration=0.1)
        print(f"[{time.strftime('%H:%M:%S')}] Nudged cursor.")
except KeyboardInterrupt:
    print("\nMouse jiggler stopped.")