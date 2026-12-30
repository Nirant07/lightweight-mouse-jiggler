import ctypes
import time

# Windows API constants for mouse movement
MOUSEEVENTF_MOVE = 0x0001
INTERVAL_SECONDS = 10

print(f"Standard-library jiggler active (every {INTERVAL_SECONDS}s). Press Ctrl+C to stop.")

try:
    while True:
        time.sleep(INTERVAL_SECONDS)
        # Relative move: 1 pixel right, then 1 pixel left
        ctypes.windll.user32.mouse_event(MOUSEEVENTF_MOVE, 5, 0, 0, 0)
        time.sleep(0.1)
        ctypes.windll.user32.mouse_event(MOUSEEVENTF_MOVE, -5, 0, 0, 0)
except KeyboardInterrupt:
    print("\nStopped.")