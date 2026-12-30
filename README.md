# Lightweight Mouse Jiggler (Keep-Awake Scripts)

A collection of three minimal, lightweight **mouse jiggler** and **keep-awake** scripts built to prevent your computer from going to sleep, locking the screen, or triggering idle timeouts during long-running tasks.

Whether you are on a personal machine with full admin rights or a restricted office laptop where installing external libraries is blocked, this repository provides a clean, resource-friendly solution tailored to your environment.

---

## Why I Built This (And Why It's Needed)

Modern operating systems aggressively enforce sleep timers and screen locks to save power and improve security. While this is great when you step away from your desk, it becomes a major bottleneck when you are running:
* **Long software builds, compilations, or simulations** that pause or fail if the machine goes to sleep.
* **Large file downloads, backups, or data transfers** that drop when network interfaces enter power-saving mode.
* **Presentations, monitoring dashboards, or live logs** that need to stay visible without manual babysitting.

Existing solutions are often either bloated desktop apps, untrusted executables downloaded from random websites, or scripts that require third-party dependencies you aren't allowed to install on locked-down workstations.

I built this repository to have **three transparent, readable, zero-bloat scripts** that you can inspect line-by-line and run immediately—progressing from a standard cross-platform Python script down to a zero-install native Windows Batch file.

---

## Which Script Should You Use?

Use this matrix to pick the right script for your situation:

| Script | Dependencies | OS Support | Admin / `pip` Needed? | Best Under These Circumstances |
| :--- | :--- | :--- | :--- | :--- |
| **`jiggler_pyautogui.py`** | Python 3 + `pyautogui` | Windows, macOS, Linux | Yes (`pip install`) | **Personal PCs** where you can freely install packages and want a clean, cross-platform script. |
| **`jiggler_std.py`** | Python 3 Standard Library (`ctypes`) | Windows | No (`pip` not needed) | **Restricted Windows PCs** that have Python installed, but block `pip` or external libraries. |
| **`jiggler_f15.bat`** | None (Built-in Windows tools) | Windows | No (Zero installs) | **Locked-down office laptops** with no Python, no admin rights, and strict installation policies. |

---

## How Each Script Is Made (Under the Hood)

### 1. `jiggler_pyautogui.py` (Cross-Platform Python)
* **How it works:** Uses the popular `pyautogui` library to send OS-agnostic relative mouse movement events (`moveRel`).
* **What it does each cycle:**
  1. Sleeps for `INTERVAL_SECONDS` (default: `60`).
  2. Moves the cursor slightly right (`NUDGE_PIXELS`, default: `5`).
  3. Immediately moves it back left by the exact same amount so your cursor stays where you left it.
* **Why `FAILSAFE = False` is set:** `pyautogui` throws a crash/abort exception if the cursor happens to be sitting at pixel `(0, 0)` (the top-left corner). Disabling the failsafe ensures the script doesn't exit unexpectedly if your mouse rests in a corner.

### 2. `jiggler_std.py` (Zero-Dependency Python for Windows)
* **How it works:** Completely removes third-party dependencies by using Python's built-in `ctypes` module to talk directly to Windows' native `user32.dll` library.
* **What it does each cycle:**
  1. Sleeps for `INTERVAL_SECONDS` (default: `60`).
  2. Calls `ctypes.windll.user32.mouse_event(0x0001, 1, 0, 0, 0)` (`0x0001` is the Windows `MOUSEEVENTF_MOVE` flag) to nudge the cursor **1 pixel right**.
  3. Pauses for `0.1` seconds.
  4. Nudges the cursor **1 pixel back left** (`-1, 0`).
* **Why you won't see it move:** On a 1080p or 4K screen, a 1-pixel nudge that snaps back in 0.1 seconds is virtually invisible to the human eye—yet Windows still registers it as active hardware input and resets the idle timer.
* **Resource footprint:** Typically uses ~10–15 MB of RAM and practically zero CPU while sleeping.

### 3. `jiggler_f15.bat` (Zero-Install Windows Batch / PowerShell)
* **How it works:** A tiny `.bat` wrapper that launches Windows' built-in PowerShell with `-NoProfile -ExecutionPolicy Bypass` (so it can run even if standard `.ps1` scripts are restricted by policy). It instantiates the native `WScript.Shell` COM object to simulate keystrokes.
* **What it does each cycle:**
  1. Calls `$ws.SendKeys('{F15}')` to press the virtual **`F15`** key.
  2. Prints a timestamped heartbeat to the terminal (e.g., `[13:45:10] Sent F15 keep-awake signal`) so you know for a fact it is running.
  3. Sleeps for `60` seconds and repeats.
* **Why `F15`?** Almost no physical keyboards have an `F15` key. Sending `F15` resets the OS idle timer without typing stray characters into your editor, triggering accidental shortcuts, or touching your mouse cursor at all.

---

## Setup & Usage

### Option 1: Cross-Platform Python (`jiggler_pyautogui.py`)
```bash
pip install pyautogui
python jiggler_pyautogui.py
```
> **Linux (Ubuntu/Debian) note:** If you encounter a `tkinter` or display error when running `pyautogui`, install the system dependency once:
> ```bash
> sudo apt install python3-tk python3-dev
> ```

### Option 2: Zero-Dependency Python (`jiggler_std.py`)
No installation required. Simply run:
```bash
python jiggler_std.py
```

### Option 3: Zero-Install Windows Batch (`jiggler_f15.bat`)
No Python or installation required.
* **Double-click** `jiggler_f15.bat` in File Explorer (a terminal window titled `Mouse Jiggler (Running)` will open showing timestamped logs).
* Or run it from Command Prompt / PowerShell:
  ```cmd
  .\jiggler_f15.bat
  ```

### Stopping Any Script
Focus the terminal window and press **`Ctrl + C`** (or simply close the terminal window).

---

## Configuration Guide (Customize to Your Needs)

Open any script in a plain text editor (Notepad, VS Code, etc.) to adjust how it behaves:

### 1. Change the Time Interval
* **Python scripts (`jiggler_pyautogui.py` & `jiggler_std.py`):**
  Edit `INTERVAL_SECONDS` at the top of the file.
  ```python
  INTERVAL_SECONDS = 30  # Triggers every 30 seconds instead of 60
  ```
* **Batch script (`jiggler_f15.bat`):**
  Edit the `-Seconds` value at the end of the PowerShell command.
  ```bat
  Start-Sleep -Seconds 30
  ```
> **Tip:** Set the interval slightly shorter than your system's shortest sleep/lock timeout (for example, if your screen locks after 5 minutes, an interval of `60`–`120` seconds is plenty).

### 2. Make the Movement Visible (For Testing)
Because the default 1-pixel nudge in `jiggler_std.py` is virtually invisible, you can temporarily increase the distance and shorten the wait time to confirm it is firing:
```python
INTERVAL_SECONDS = 5

# Inside the loop:
ctypes.windll.user32.mouse_event(MOUSEEVENTF_MOVE, 50, 0, 0, 0)
time.sleep(0.3)
ctypes.windll.user32.mouse_event(MOUSEEVENTF_MOVE, -50, 0, 0, 0)
```
Once verified, revert back to `1` / `-1` and `INTERVAL_SECONDS = 60`.

### 3. Switch `jiggler_pyautogui.py` to a Key Press Instead
If a specific application ignores subtle mouse movements, you can swap the two `moveRel` lines in `jiggler_pyautogui.py` for a harmless key tap:
```python
pyautogui.press('shift')
```

---

## Practical Notes & Disclaimer

* **Corporate IT Policies:** Always comply with your organization's IT and acceptable-use policies before running automation scripts on company-owned hardware. Endpoint security tools (such as Defender for Endpoint or CrowdStrike) can occasionally flag scripts that programmatically simulate mouse or keyboard input.
* **No-Input Alternative:** If you only need to keep your screen awake during a long download or build without simulating input at all, opening a blank **PowerPoint in Slideshow mode** is a simple, non-scripted workaround.
* **Intended Use:** This project is intended strictly for legitimate productivity, testing, and system-administration tasks.

---

## License

Distributed under the [MIT License](LICENSE).