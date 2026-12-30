import ctypes
import sys
import time

MOUSEEVENTF_MOVE = 0x0001
DEFAULT_INTERVAL = 10

try:
    interval = int(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_INTERVAL
except ValueError:
    print(f"Invalid interval '{sys.argv[1]}', using default {DEFAULT_INTERVAL}s.")
    interval = DEFAULT_INTERVAL

print(f"Standard-library jiggler active (every {interval}s). Press Ctrl+C to stop.")

try:
    while True:
        time.sleep(interval)
        ctypes.windll.user32.mouse_event(MOUSEEVENTF_MOVE, 5, 0, 0, 0)
        time.sleep(0.1)
        ctypes.windll.user32.mouse_event(MOUSEEVENTF_MOVE, -5, 0, 0, 0)
        print(f"[{time.strftime('%H:%M:%S')}] Nudged cursor.")
except KeyboardInterrupt:
    print("\nStopped.")