# Lightweight Mouse Jiggler (Keep-Awake Scripts)

A collection of four minimal, lightweight **mouse jiggler** and **keep-awake** scripts built to prevent your computer from going to sleep, locking the screen, or triggering idle timeouts during long-running tasks.

Whether you are on a personal machine with full admin rights or a restricted office laptop where installing external libraries is blocked, this repository provides a clean, resource-friendly solution tailored to your environment—including a **smart idle-detection mode** that only nudges your cursor when you are actually away.

---

## Why I Built This (And Why It's Needed)

Modern operating systems aggressively enforce sleep timers and screen locks to save power and improve security. While this is great when you step away from your desk, it becomes a major bottleneck when you are running:
* **Long software builds, compilations, or simulations** that pause or fail if the machine goes to sleep.
* **Large file downloads, backups, or data transfers** that drop when network interfaces enter power-saving mode.
* **Presentations, monitoring dashboards, or live logs** that need to stay visible without manual babysitting.

Existing solutions are often bloated desktop apps, untrusted executables, or scripts that require third-party dependencies you aren't allowed to install on locked-down workstations.

I built this repository to have **transparent, readable, zero-bloat scripts** that you can inspect line-by-line and run immediately—from a cross-platform Python script down to a zero-install native Windows Batch file.

---

## Which Script Should You Use?

| Script | Dependencies | OS Support | Admin / `pip` Needed? | Best Under These Circumstances |
| :--- | :--- | :--- | :--- | :--- |
| **`smart_jiggler.py`** | Python 3 Standard Library (`ctypes`) | Windows | No (`pip` not needed) | **Daily driver on restricted Windows PCs** — only nudges when you're actually idle, never interrupts active work. |
| **`jiggler_std.py`** | Python 3 Standard Library (`ctypes`) | Windows | No (`pip` not needed) | **Restricted Windows PCs** that have Python installed, where you want a simple fixed-interval jiggler. |
| **`jiggler.bat`** | None (Built-in Windows tools) | Windows | No (Zero installs) | **Locked-down office laptops** with no Python, no admin rights, and strict installation policies. |
| **`jiggler_pyautogui.py`** | Python 3 + `pyautogui` | Windows, macOS, Linux | Yes (`pip install`) | **Personal PCs** where you can freely install packages and want a clean, cross-platform script. |

---

## How Each Script Works (Under the Hood)

All four scripts share the same core behavior:
* **Default interval:** `10` seconds (if you run the script with no arguments).
* **Custom interval:** Pass any number of seconds right in the terminal run command (e.g., `30`).
* **Timestamped heartbeat:** Prints a live log line each time it triggers so you can easily verify it is running.

### 1. `smart_jiggler.py` (Zero-Dependency Python + Idle Detection)
* **How it works:** Uses Python's built-in `ctypes` module to poll Windows' native `GetLastInputInfo` API (`user32.dll`) alongside `GetTickCount` (`kernel32.dll`) to calculate exactly how many seconds have passed since your last real mouse or keyboard input.
* **What it does each cycle:**
  1. Checks your idle time every `1` second.
  2. While you are actively typing or moving the mouse, it does **nothing** and stays completely out of your way.
  3. Only once your idle time reaches the interval (default: `10`s) does it nudge the cursor **1 pixel right**, wait `0.1`s, and move it **1 pixel back left** via `mouse_event`.
  4. Sleeps for the interval duration before checking again.

### 2. `jiggler_std.py` (Zero-Dependency Python for Windows)
* **How it works:** Uses Python's built-in `ctypes` module to call Windows' native `user32.dll` (`mouse_event`) API directly—no third-party packages required.
* **What it does each cycle:**
  1. Sleeps for the interval duration (default: `10`s).
  2. Sends `MOUSEEVENTF_MOVE` (`0x0001`) to nudge the cursor **1 pixel right**, pauses `0.1`s, and moves **1 pixel back left**.
* **Why you won't see it move:** On a 1080p or 4K screen, a 1-pixel nudge that snaps back in 0.1 seconds is virtually invisible to the human eye—yet Windows still registers it as hardware input and resets the idle timer.

### 3. `jiggler.bat` (Zero-Install Windows Batch / PowerShell)
* **How it works:** A lightweight `.bat` wrapper that launches Windows' built-in PowerShell with `-NoProfile -ExecutionPolicy Bypass` (so it can run even when standalone `.ps1` scripts are restricted). It uses the native `WScript.Shell` COM object to simulate keystrokes.
* **What it does each cycle:**
  1. Sends a virtual **`F15`** keystroke (`$ws.SendKeys('{F15}')`).
  2. Prints a timestamped log (e.g., `[13:45:10] Sent F15 keep-awake signal`).
  3. Sleeps for the interval duration (default: `10`s) and repeats.
* **Why `F15`?** Most physical keyboards do not have an `F15` key. Sending `F15` resets the OS idle timer without typing stray characters, triggering accidental shortcuts, or touching your mouse cursor.

### 4. `jiggler_pyautogui.py` (Cross-Platform Python)
* **How it works:** Uses the `pyautogui` library to send OS-agnostic relative mouse movement events (`moveRel`).
* **What it does each cycle:** Sleeps for the interval duration (default: `10`s), nudges the cursor `5` pixels right, and immediately moves it `5` pixels back left.
* **Why `FAILSAFE = False` is set:** Prevents `pyautogui` from crashing if your cursor happens to be resting at `(0, 0)` (the top-left corner of the screen).

---

## Setup & Usage

Every script defaults to **10 seconds** when run normally, or accepts a **custom interval in seconds** as an optional argument.

### 1. `smart_jiggler.py` (Recommended for Windows)
```bash
# Default (triggers after 10s of inactivity)
python smart_jiggler.py

# Custom interval (triggers after 30s of inactivity)
python smart_jiggler.py 30
```

### 2. `jiggler_std.py` (Fixed-Interval Zero-Dependency Windows)
```bash
# Default (10s)
python jiggler_std.py

# Custom interval (30s)
python jiggler_std.py 30
```

### 3. `jiggler.bat` (Zero-Install Windows Batch)
* **Double-click** `jiggler.bat` in File Explorer to run with the default **10-second** interval.
* Or pass a custom interval from Command Prompt / PowerShell:
```cmd
# Default (10s)
.\jiggler.bat

# Custom interval (30s)
.\jiggler.bat 30
```

### 4. `jiggler_pyautogui.py` (Cross-Platform)
```bash
pip install pyautogui

# Default (10s)
python jiggler_pyautogui.py

# Custom interval (30s)
python jiggler_pyautogui.py 30
```
> **Linux (Ubuntu/Debian) note:** If you hit a `tkinter` or display error with `pyautogui`, install the system dependency once:
> ```bash
> sudo apt install python3-tk python3-dev
> ```

### Stopping Any Script
Focus the terminal window and press **`Ctrl + C`** (or close the terminal window).

---

## Practical Notes & Disclaimer

* **Corporate IT Policies:** Always comply with your organization's IT and acceptable-use policies before running automation scripts on company-owned hardware. Endpoint security tools (such as Defender for Endpoint or CrowdStrike) can occasionally flag scripts that programmatically simulate mouse or keyboard input.
* **Testing Tip:** If you want to physically watch the cursor jump in `jiggler_std.py` or `smart_jiggler.py`, temporarily change the `1` and `-1` pixel offsets to `50` and `-50`, verify it works, and change them back.
* **Intended Use:** This project is intended for legitimate productivity, testing, and system-administration tasks.

---

## License

Distributed under the [MIT License](LICENSE).