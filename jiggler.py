import time
import pyautogui

# Disable the corner failsafe so it doesn't crash if your cursor is at (0,0)
pyautogui.FAILSAFE = False

INTERVAL_SECONDS = 10  # How often to nudge the mouse
NUDGE_PIXELS = 5       # Distance to move right and back

print(f"Mouse jiggler active (every {INTERVAL_SECONDS}s). Press Ctrl+C to stop.")

try:
    while True:
        time.sleep(INTERVAL_SECONDS)
        
        # Nudge right, pause briefly, and move right back
        pyautogui.moveRel(NUDGE_PIXELS, 0, duration=0.1)
        pyautogui.moveRel(-NUDGE_PIXELS, 0, duration=0.1)
        
except KeyboardInterrupt:
    print("\nMouse jiggler stopped.")