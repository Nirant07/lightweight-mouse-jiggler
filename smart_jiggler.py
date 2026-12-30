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

class LASTINPUTINFO(ctypes.Structure):
    _fields_ = [("cbSize", ctypes.c_uint), ("dwTime", ctypes.c_uint)]

def get_idle_seconds():
    lii = LASTINPUTINFO()
    lii.cbSize = ctypes.sizeof(LASTINPUTINFO)
    if ctypes.windll.user32.GetLastInputInfo(ctypes.byref(lii)):
        millis = ctypes.windll.kernel32.GetTickCount() - lii.dwTime
        return millis / 1000.0
    return 0

print(f"Smart jiggler active (triggers after {interval}s idle). Press Ctrl+C to stop.")

try:
    while True:
        idle = get_idle_seconds()
        if idle >= interval:
            ctypes.windll.user32.mouse_event(MOUSEEVENTF_MOVE, 5, 0, 0, 0)
            time.sleep(0.1)
            ctypes.windll.user32.mouse_event(MOUSEEVENTF_MOVE, -5, 0, 0, 0)
            print(f"[{time.strftime('%H:%M:%S')}] Idle for {int(idle)}s -> nudged cursor.")
            time.sleep(interval)
        else:
            time.sleep(1)
except KeyboardInterrupt:
    print("\nSmart jiggler stopped.")