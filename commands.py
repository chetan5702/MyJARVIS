"""
commands.py — All voice command handlers for Windows Voice Control System

CATEGORIES:
  1. Application Control   — open/close apps
  2. System Control        — volume, brightness, power
  3. Window Management     — minimize, maximize, switch
  4. Web & Browser         — search, open sites
  5. File & Folder Ops     — create, open, navigate
  6. Mouse & Keyboard      — click, type, scroll
  7. System Information    — battery, time, CPU
  8. Media Control         — play, pause, skip
  9. Clipboard             — copy, paste
  10. Utilities            — screenshot, help, stop
"""

import os
import sys
import time
import datetime
import subprocess
import threading
import webbrowser

import pyautogui
import psutil
import pyperclip        # clipboard operations

# Safety: prevent pyautogui from hard-crashing on edge of screen
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.15


class CommandHandler:

    def __init__(self, assistant):
        self.assistant = assistant

        # ── Keyword → handler map ──────────────────────────────
        # Order matters: more specific phrases should come before general ones
        self.command_map = [
            # ── POWER ──
            ("shut down",          self.shutdown_pc),
            ("restart",            self.restart_pc),
            ("log out",            self.logout),
            ("lock screen",        self.lock_screen),
            ("sleep",              self.sleep_pc),
            ("hibernate",          self.hibernate_pc),
            ("cancel shutdown",    self.cancel_shutdown),

            # ── VOLUME ──
            ("volume up",          self.volume_up),
            ("volume down",        self.volume_down),
            ("increase volume",    self.volume_up),
            ("decrease volume",    self.volume_down),
            ("mute",               self.mute),
            ("unmute",             self.mute),

            # ── BRIGHTNESS ──
            ("brightness up",      self.brightness_up),
            ("brightness down",    self.brightness_down),
            ("increase brightness",self.brightness_up),
            ("decrease brightness",self.brightness_down),

            # ── SCREENSHOT ──
            ("take screenshot",    self.take_screenshot),
            ("screenshot",         self.take_screenshot),
            ("capture screen",     self.take_screenshot),

            # ── WINDOW MANAGEMENT ──
            ("minimize",           self.minimize_window),
            ("maximize",           self.maximize_window),
            ("close window",       self.close_window),
            ("close tab",          self.close_tab),
            ("switch window",      self.switch_window),
            ("switch tab",         self.switch_tab),
            ("new tab",            self.new_tab),
            ("full screen",        self.full_screen),
            ("show desktop",       self.show_desktop),
            ("snap left",          self.snap_left),
            ("snap right",         self.snap_right),

            # ── APPS — BROWSERS ──
            ("open chrome",        self.open_chrome),
            ("open edge",          self.open_edge),
            ("open firefox",       self.open_firefox),
            ("open brave",         self.open_brave),

            # ── APPS — OFFICE & PRODUCTIVITY ──
            ("open notepad",       self.open_notepad),
            ("open word",          self.open_word),
            ("open excel",         self.open_excel),
            ("open powerpoint",    self.open_powerpoint),
            ("open calculator",    self.open_calculator),
            ("open calendar",      self.open_calendar),

            # ── APPS — SYSTEM ──
            ("open file explorer", self.open_explorer),
            ("open explorer",      self.open_explorer),
            ("open task manager",  self.open_task_manager),
            ("open settings",      self.open_settings),
            ("open control panel", self.open_control_panel),
            ("open device manager",self.open_device_manager),
            ("open cmd",           self.open_cmd),
            ("open terminal",      self.open_cmd),
            ("open powershell",    self.open_powershell),
            ("open paint",         self.open_paint),
            ("open snipping tool", self.open_snipping),

            # ── APPS — MEDIA & FUN ──
            ("open vlc",           self.open_vlc),
            ("open spotify",       self.open_spotify),
            ("open discord",       self.open_discord),
            ("open teams",         self.open_teams),
            ("open zoom",          self.open_zoom),
            ("open vs code",       self.open_vscode),
            ("open visual studio", self.open_vscode),
            ("open camera",        self.open_camera),

            # ── WEB ──
            ("open youtube",       self.open_youtube),
            ("open google",        self.open_google),
            ("open gmail",         self.open_gmail),
            ("open facebook",      self.open_facebook),
            ("open twitter",       self.open_twitter),
            ("open instagram",     self.open_instagram),
            ("open github",        self.open_github),
            ("open whatsapp",      self.open_whatsapp),
            ("open netflix",       self.open_netflix),
            ("open amazon",        self.open_amazon),

            # ── MOUSE & KEYBOARD ──
            ("click",              self.click),
            ("right click",        self.right_click),
            ("double click",       self.double_click),
            ("scroll up",          self.scroll_up),
            ("scroll down",        self.scroll_down),
            ("press enter",        self.press_enter),
            ("press escape",       self.press_escape),
            ("press space",        self.press_space),
            ("press tab",          self.press_tab),
            ("press backspace",    self.press_backspace),
            ("press delete",       self.press_del),
            ("go back",            self.go_back),
            ("go forward",         self.go_forward),
            ("refresh",            self.refresh),
            ("select all",         self.select_all),
            ("undo",               self.undo),
            ("redo",               self.redo),
            ("save",               self.save),
            ("save as",            self.save_as),
            ("find",               self.open_find),
            ("zoom in",            self.zoom_in),
            ("zoom out",           self.zoom_out),

            # ── CLIPBOARD ──
            ("copy",               self.copy),
            ("paste",              self.paste),
            ("cut",                self.cut),

            # ── SYSTEM INFORMATION ──
            ("battery",            self.battery_status),
            ("what time",          self.tell_time),
            ("what is the time",   self.tell_time),
            ("what date",          self.tell_date),
            ("what day",           self.tell_date),
            ("cpu usage",          self.cpu_usage),
            ("memory usage",       self.memory_usage),
            ("ram usage",          self.memory_usage),
            ("disk space",         self.disk_space),
            ("ip address",         self.ip_address),
            ("wifi",               self.wifi_status),
            ("internet speed",     self.internet_check),

            # ── MEDIA KEYS ──
            ("play",               self.media_play_pause),
            ("pause",              self.media_play_pause),
            ("next song",          self.media_next),
            ("previous song",      self.media_prev),
            ("skip",               self.media_next),

            # ── FOLDER / FILE ──
            ("create folder",      self.create_folder),
            ("open desktop",       self.open_desktop),
            ("open downloads",     self.open_downloads),
            ("open documents",     self.open_documents),
            ("empty recycle bin",  self.empty_recycle),

            # ── UTILITIES ──
            ("help",               self.show_help),
            ("stop",               self.stop),
            ("exit",               self.stop),
            ("quit",               self.stop),
            ("what can you do",    self.show_help),
        ]

    # ─────────────────────────────────────────────────────────
    #  CORE HELPERS
    # ─────────────────────────────────────────────────────────
    def speak(self, text: str):
        self.assistant.speak(text)

    def run(self, *args):
        """Run a subprocess without blocking."""
        try:
            subprocess.Popen(args, shell=False)
        except FileNotFoundError:
            subprocess.Popen(list(args), shell=True)
        except Exception as exc:
            print(f"  ⚠️  subprocess error: {exc}")

    def hotkey(self, *keys):
        try:
            pyautogui.hotkey(*keys)
        except Exception as exc:
            print(f"  ⚠️  hotkey error: {exc}")
            self.speak("I couldn't perform the keyboard action.")

    def _execute_handler(self, handler, command: str):
        try:
            handler(command)
        except Exception as exc:
            print(f"  ⚠️  Handler error for '{command}': {exc}")
            self.speak(
                "Sorry, I ran into an issue while executing that command."
            )

    # ─────────────────────────────────────────────────────────
    #  COMMAND DISPATCHER
    # ─────────────────────────────────────────────────────────
    def execute(self, command: str):
        command = command.lower().strip()
        print(f"  ⚡  Processing : '{command}'")

        # Special compound commands first
        if command.startswith("search for ") or command.startswith("search "):
            query = command.replace("search for", "").replace("search", "").strip()
            self.web_search(query)
            return

        if command.startswith("type "):
            text = command[5:].strip()
            self.type_text(text)
            return

        if command.startswith("open "):
            remaining = command[5:].strip()
            # Check if it matches any known "open X" command
            matched = self._try_match(command)
            if not matched:
                self.open_generic_app(remaining)
            return

        if "move mouse to" in command or "mouse to" in command:
            self.move_mouse(command)
            return

        # General keyword scan
        self._try_match(command, speak_not_found=True)

    def _try_match(self, command: str, speak_not_found: bool = False) -> bool:
        for keyword, handler in self.command_map:
            if keyword in command:
                self._execute_handler(handler, command)
                return True
        if speak_not_found:
            self.speak(
                f"I didn't recognise that command. "
                f"Say 'Jarvis help' to hear what I can do."
            )
        return False

    # ─────────────────────────────────────────────────────────
    #  1. POWER CONTROLS
    # ─────────────────────────────────────────────────────────
    def shutdown_pc(self, cmd=""):
        self.speak("Shutting down in 10 seconds. Say cancel shutdown to stop.")
        subprocess.run(["shutdown", "/s", "/t", "10"])

    def restart_pc(self, cmd=""):
        self.speak("Restarting in 10 seconds.")
        subprocess.run(["shutdown", "/r", "/t", "10"])

    def logout(self, cmd=""):
        self.speak("Logging out.")
        subprocess.run(["shutdown", "/l"])

    def lock_screen(self, cmd=""):
        self.speak("Locking screen.")
        subprocess.run(["rundll32.exe", "user32.dll,LockWorkStation"])

    def sleep_pc(self, cmd=""):
        self.speak("Going to sleep.")
        subprocess.run(["rundll32.exe", "powrprof.dll,SetSuspendState", "0", "1", "0"])

    def hibernate_pc(self, cmd=""):
        self.speak("Hibernating.")
        subprocess.run(["shutdown", "/h"])

    def cancel_shutdown(self, cmd=""):
        subprocess.run(["shutdown", "/a"])
        self.speak("Shutdown cancelled.")

    # ─────────────────────────────────────────────────────────
    #  2. VOLUME
    # ─────────────────────────────────────────────────────────
    def volume_up(self, cmd=""):
        for _ in range(8):
            pyautogui.press("volumeup")
        self.speak("Volume increased.")

    def volume_down(self, cmd=""):
        for _ in range(8):
            pyautogui.press("volumedown")
        self.speak("Volume decreased.")

    def mute(self, cmd=""):
        pyautogui.press("volumemute")
        self.speak("Volume toggled.")

    # ─────────────────────────────────────────────────────────
    #  3. BRIGHTNESS  (requires WMI — works on most laptops)
    # ─────────────────────────────────────────────────────────
    def _set_brightness(self, level: int):
        ps_cmd = (
            f"(Get-WmiObject -Namespace root/WMI "
            f"-Class WmiMonitorBrightnessMethods)"
            f".WmiSetBrightness(1,{level})"
        )
        subprocess.run(["powershell", "-command", ps_cmd], capture_output=True)

    def brightness_up(self, cmd=""):
        self._set_brightness(80)
        self.speak("Brightness increased.")

    def brightness_down(self, cmd=""):
        self._set_brightness(30)
        self.speak("Brightness decreased.")

    # ─────────────────────────────────────────────────────────
    #  4. SCREENSHOT
    # ─────────────────────────────────────────────────────────
    def take_screenshot(self, cmd=""):
        ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        path = os.path.join(os.path.expanduser("~"), "Desktop", f"screenshot_{ts}.png")
        img = pyautogui.screenshot()
        img.save(path)
        self.speak(f"Screenshot saved to your Desktop as screenshot_{ts}.png")

    # ─────────────────────────────────────────────────────────
    #  5. WINDOW MANAGEMENT
    # ─────────────────────────────────────────────────────────
    def minimize_window(self, cmd=""):
        self.hotkey("win", "down")
        self.speak("Window minimized.")

    def maximize_window(self, cmd=""):
        self.hotkey("win", "up")
        self.speak("Window maximized.")

    def close_window(self, cmd=""):
        self.hotkey("alt", "f4")
        self.speak("Window closed.")

    def close_tab(self, cmd=""):
        self.hotkey("ctrl", "w")
        self.speak("Tab closed.")

    def switch_window(self, cmd=""):
        self.hotkey("alt", "tab")

    def switch_tab(self, cmd=""):
        self.hotkey("ctrl", "tab")

    def new_tab(self, cmd=""):
        self.hotkey("ctrl", "t")
        self.speak("New tab opened.")

    def full_screen(self, cmd=""):
        pyautogui.press("f11")
        self.speak("Toggled full screen.")

    def show_desktop(self, cmd=""):
        self.hotkey("win", "d")
        self.speak("Showing desktop.")

    def snap_left(self, cmd=""):
        self.hotkey("win", "left")

    def snap_right(self, cmd=""):
        self.hotkey("win", "right")

    # ─────────────────────────────────────────────────────────
    #  6. OPEN APPS — BROWSERS
    # ─────────────────────────────────────────────────────────
    def _try_open(self, exe_names: list, fallback_url: str = "", label: str = ""):
        for exe in exe_names:
            try:
                subprocess.Popen([exe])
                self.speak(f"Opening {label}.")
                return
            except Exception:
                pass
        if fallback_url:
            webbrowser.open(fallback_url)
            self.speak(f"Opening {label} in your browser.")
        else:
            self.speak(f"Could not find {label} on this computer.")

    def open_chrome(self, cmd=""):
        self._try_open(
            ["chrome.exe",
             r"C:\Program Files\Google\Chrome\Application\chrome.exe",
             r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"],
            "https://google.com", "Chrome"
        )

    def open_edge(self, cmd=""):
        self._try_open(["msedge.exe"], "https://bing.com", "Edge")

    def open_firefox(self, cmd=""):
        self._try_open(
            ["firefox.exe",
             r"C:\Program Files\Mozilla Firefox\firefox.exe"],
            "https://google.com", "Firefox"
        )

    def open_brave(self, cmd=""):
        self._try_open(
            [r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"],
            "", "Brave"
        )

    # ─────────────────────────────────────────────────────────
    #  7. OPEN APPS — OFFICE & SYSTEM
    # ─────────────────────────────────────────────────────────
    def open_notepad(self, cmd=""):
        subprocess.Popen(["notepad.exe"])
        self.speak("Opening Notepad.")

    def open_word(self, cmd=""):
        self._try_open(["WINWORD.EXE"], "", "Microsoft Word")

    def open_excel(self, cmd=""):
        self._try_open(["EXCEL.EXE"], "", "Microsoft Excel")

    def open_powerpoint(self, cmd=""):
        self._try_open(["POWERPNT.EXE"], "", "PowerPoint")

    def open_calculator(self, cmd=""):
        subprocess.Popen(["calc.exe"])
        self.speak("Opening Calculator.")

    def open_calendar(self, cmd=""):
        subprocess.Popen(["outlookcal:"], shell=True)
        self.speak("Opening Calendar.")

    def open_explorer(self, cmd=""):
        subprocess.Popen(["explorer.exe"])
        self.speak("Opening File Explorer.")

    def open_task_manager(self, cmd=""):
        subprocess.Popen(["taskmgr.exe"])
        self.speak("Opening Task Manager.")

    def open_settings(self, cmd=""):
        subprocess.Popen(["ms-settings:"], shell=True)
        self.speak("Opening Settings.")

    def open_control_panel(self, cmd=""):
        subprocess.Popen(["control.exe"])
        self.speak("Opening Control Panel.")

    def open_device_manager(self, cmd=""):
        subprocess.Popen(["devmgmt.msc"], shell=True)
        self.speak("Opening Device Manager.")

    def open_cmd(self, cmd=""):
        subprocess.Popen(["cmd.exe"])
        self.speak("Opening Command Prompt.")

    def open_powershell(self, cmd=""):
        subprocess.Popen(["powershell.exe"])
        self.speak("Opening PowerShell.")

    def open_paint(self, cmd=""):
        subprocess.Popen(["mspaint.exe"])
        self.speak("Opening Paint.")

    def open_snipping(self, cmd=""):
        subprocess.Popen(["snippingtool.exe"])
        self.speak("Opening Snipping Tool.")

    def open_camera(self, cmd=""):
        subprocess.Popen(["microsoft.windows.camera:"], shell=True)
        self.speak("Opening Camera.")

    # ─────────────────────────────────────────────────────────
    #  8. OPEN APPS — MEDIA & COMMUNICATION
    # ─────────────────────────────────────────────────────────
    def open_vlc(self, cmd=""):
        self._try_open(
            [r"C:\Program Files\VideoLAN\VLC\vlc.exe",
             r"C:\Program Files (x86)\VideoLAN\VLC\vlc.exe"],
            "", "VLC"
        )

    def open_spotify(self, cmd=""):
        self._try_open(
            [os.path.join(os.getenv("APPDATA",""), "Spotify", "Spotify.exe")],
            "https://open.spotify.com", "Spotify"
        )

    def open_discord(self, cmd=""):
        self._try_open(
            [os.path.join(os.getenv("LOCALAPPDATA",""), "Discord", "Update.exe"),
             "discord.exe"],
            "https://discord.com/app", "Discord"
        )

    def open_teams(self, cmd=""):
        self._try_open(["ms-teams:"], "https://teams.microsoft.com", "Microsoft Teams")

    def open_zoom(self, cmd=""):
        self._try_open(["zoom.exe"], "https://zoom.us", "Zoom")

    def open_vscode(self, cmd=""):
        self._try_open(["code.exe"], "", "VS Code")

    def open_generic_app(self, app_name: str):
        """Try to open any app by name."""
        if not app_name:
            self.speak("Please tell me which app to open.")
            return

        try:
            subprocess.Popen([f"{app_name}.exe"])
            self.speak(f"Opening {app_name}.")
            return
        except Exception:
            pass

        try:
            subprocess.Popen([app_name])
            self.speak(f"Opening {app_name}.")
        except Exception:
            self.speak(f"I couldn't find {app_name} on your computer.")

    # ─────────────────────────────────────────────────────────
    #  9. WEB SITES
    # ─────────────────────────────────────────────────────────
    def web_search(self, query: str):
        if query:
            url = "https://www.google.com/search?q=" + "+".join(query.split())
            webbrowser.open(url)
            self.speak(f"Searching for {query}.")
        else:
            self.speak("What would you like to search for?")

    def open_youtube(self, cmd=""):
        webbrowser.open("https://youtube.com")
        self.speak("Opening YouTube.")

    def open_google(self, cmd=""):
        webbrowser.open("https://google.com")
        self.speak("Opening Google.")

    def open_gmail(self, cmd=""):
        webbrowser.open("https://gmail.com")
        self.speak("Opening Gmail.")

    def open_facebook(self, cmd=""):
        webbrowser.open("https://facebook.com")
        self.speak("Opening Facebook.")

    def open_twitter(self, cmd=""):
        webbrowser.open("https://twitter.com")
        self.speak("Opening Twitter.")

    def open_instagram(self, cmd=""):
        webbrowser.open("https://instagram.com")
        self.speak("Opening Instagram.")

    def open_github(self, cmd=""):
        webbrowser.open("https://github.com")
        self.speak("Opening GitHub.")

    def open_whatsapp(self, cmd=""):
        webbrowser.open("https://web.whatsapp.com")
        self.speak("Opening WhatsApp Web.")

    def open_netflix(self, cmd=""):
        webbrowser.open("https://netflix.com")
        self.speak("Opening Netflix.")

    def open_amazon(self, cmd=""):
        webbrowser.open("https://amazon.in")
        self.speak("Opening Amazon.")

    # ─────────────────────────────────────────────────────────
    #  10. MOUSE & KEYBOARD
    # ─────────────────────────────────────────────────────────
    def click(self, cmd=""):
        pyautogui.click()

    def right_click(self, cmd=""):
        pyautogui.rightClick()

    def double_click(self, cmd=""):
        pyautogui.doubleClick()

    def scroll_up(self, cmd=""):
        pyautogui.scroll(8)

    def scroll_down(self, cmd=""):
        pyautogui.scroll(-8)

    def move_mouse(self, cmd: str):
        # Parse "move mouse to center" or "move mouse to 500 300"
        try:
            parts = cmd.split()
            x = int(parts[-2])
            y = int(parts[-1])
            pyautogui.moveTo(x, y, duration=0.5)
            self.speak(f"Mouse moved to {x}, {y}.")
        except Exception:
            sw, sh = pyautogui.size()
            pyautogui.moveTo(sw // 2, sh // 2, duration=0.5)

    def type_text(self, text: str):
        pyautogui.typewrite(text, interval=0.04)
        self.speak(f"Typed: {text}")

    def press_enter(self, cmd=""):
        pyautogui.press("enter")

    def press_escape(self, cmd=""):
        pyautogui.press("escape")

    def press_space(self, cmd=""):
        pyautogui.press("space")

    def press_tab(self, cmd=""):
        pyautogui.press("tab")

    def press_backspace(self, cmd=""):
        pyautogui.press("backspace")

    def press_del(self, cmd=""):
        pyautogui.press("delete")

    def go_back(self, cmd=""):
        self.hotkey("alt", "left")

    def go_forward(self, cmd=""):
        self.hotkey("alt", "right")

    def refresh(self, cmd=""):
        pyautogui.press("f5")
        self.speak("Refreshed.")

    def select_all(self, cmd=""):
        self.hotkey("ctrl", "a")

    def undo(self, cmd=""):
        self.hotkey("ctrl", "z")
        self.speak("Undone.")

    def redo(self, cmd=""):
        self.hotkey("ctrl", "y")
        self.speak("Redone.")

    def save(self, cmd=""):
        self.hotkey("ctrl", "s")
        self.speak("Saved.")

    def save_as(self, cmd=""):
        self.hotkey("ctrl", "shift", "s")

    def open_find(self, cmd=""):
        self.hotkey("ctrl", "f")

    def zoom_in(self, cmd=""):
        self.hotkey("ctrl", "+")

    def zoom_out(self, cmd=""):
        self.hotkey("ctrl", "-")

    # ─────────────────────────────────────────────────────────
    #  11. CLIPBOARD
    # ─────────────────────────────────────────────────────────
    def copy(self, cmd=""):
        self.hotkey("ctrl", "c")
        self.speak("Copied.")

    def paste(self, cmd=""):
        self.hotkey("ctrl", "v")
        self.speak("Pasted.")

    def cut(self, cmd=""):
        self.hotkey("ctrl", "x")
        self.speak("Cut.")

    # ─────────────────────────────────────────────────────────
    #  12. SYSTEM INFORMATION
    # ─────────────────────────────────────────────────────────
    def battery_status(self, cmd=""):
        b = psutil.sensors_battery()
        if b:
            status = "charging" if b.power_plugged else "not charging"
            self.speak(f"Battery is at {int(b.percent)} percent and is {status}.")
        else:
            self.speak("Battery information is not available on this device.")

    def tell_time(self, cmd=""):
        now = datetime.datetime.now()
        self.speak(f"The time is {now.strftime('%I:%M %p')}.")

    def tell_date(self, cmd=""):
        now = datetime.datetime.now()
        self.speak(f"Today is {now.strftime('%A, %d %B %Y')}.")

    def cpu_usage(self, cmd=""):
        usage = psutil.cpu_percent(interval=1)
        self.speak(f"CPU usage is {usage} percent.")

    def memory_usage(self, cmd=""):
        mem = psutil.virtual_memory()
        avail = round(mem.available / (1024 ** 3), 1)
        self.speak(f"Memory usage is {mem.percent} percent. {avail} GB is available.")

    def disk_space(self, cmd=""):
        disk = psutil.disk_usage("C:\\")
        free = round(disk.free / (1024 ** 3), 1)
        total = round(disk.total / (1024 ** 3), 1)
        self.speak(f"C drive has {free} GB free out of {total} GB total.")

    def ip_address(self, cmd=""):
        import socket
        try:
            ip = socket.gethostbyname(socket.gethostname())
            self.speak(f"Your IP address is {ip}.")
        except Exception:
            self.speak("Could not retrieve IP address.")

    def wifi_status(self, cmd=""):
        result = subprocess.run(
            ["netsh", "wlan", "show", "interfaces"],
            capture_output=True, text=True
        )
        if "SSID" in result.stdout:
            for line in result.stdout.splitlines():
                if "SSID" in line and "BSSID" not in line:
                    ssid = line.split(":", 1)[-1].strip()
                    self.speak(f"You are connected to {ssid}.")
                    return
        self.speak("You are not connected to any Wi-Fi network.")

    def internet_check(self, cmd=""):
        import socket
        try:
            socket.create_connection(("8.8.8.8", 53), timeout=3)
            self.speak("Internet connection is active.")
        except OSError:
            self.speak("No internet connection detected.")

    # ─────────────────────────────────────────────────────────
    #  13. MEDIA KEYS
    # ─────────────────────────────────────────────────────────
    def media_play_pause(self, cmd=""):
        pyautogui.press("playpause")

    def media_next(self, cmd=""):
        pyautogui.press("nexttrack")
        self.speak("Next track.")

    def media_prev(self, cmd=""):
        pyautogui.press("prevtrack")
        self.speak("Previous track.")

    # ─────────────────────────────────────────────────────────
    #  14. FILES & FOLDERS
    # ─────────────────────────────────────────────────────────
    def create_folder(self, cmd: str = ""):
        name = (
            cmd.replace("create folder", "")
               .replace("named", "")
               .replace("called", "")
               .strip()
        )
        if not name:
            name = f"New Folder {datetime.datetime.now().strftime('%H%M%S')}"
        path = os.path.join(os.path.expanduser("~"), "Desktop", name)
        os.makedirs(path, exist_ok=True)
        self.speak(f"Folder '{name}' created on your Desktop.")

    def open_desktop(self, cmd=""):
        path = os.path.join(os.path.expanduser("~"), "Desktop")
        subprocess.Popen(["explorer.exe", path])
        self.speak("Opening Desktop folder.")

    def open_downloads(self, cmd=""):
        path = os.path.join(os.path.expanduser("~"), "Downloads")
        subprocess.Popen(["explorer.exe", path])
        self.speak("Opening Downloads folder.")

    def open_documents(self, cmd=""):
        path = os.path.join(os.path.expanduser("~"), "Documents")
        subprocess.Popen(["explorer.exe", path])
        self.speak("Opening Documents folder.")

    def empty_recycle(self, cmd=""):
        subprocess.run(
            ["powershell", "-command", "Clear-RecycleBin -Force"],
            capture_output=True
        )
        self.speak("Recycle Bin emptied.")

    # ─────────────────────────────────────────────────────────
    #  15. UTILITIES
    # ─────────────────────────────────────────────────────────
    def show_help(self, cmd=""):
        help_lines = """
╔══════════════════════════════════════════════════════╗
║               AVAILABLE VOICE COMMANDS               ║
╠══════════════════════════════════════════════════════╣
║  POWER       │ shut down / restart / lock screen     ║
║              │ sleep / hibernate / log out           ║
║  VOLUME      │ volume up / down / mute               ║
║  BRIGHTNESS  │ brightness up / down                  ║
║  SCREENSHOT  │ take screenshot / screenshot          ║
║  WINDOWS     │ minimize / maximize / close window    ║
║              │ switch window / switch tab / new tab  ║
║              │ full screen / show desktop            ║
║              │ snap left / snap right                ║
║  APPS        │ open chrome/edge/firefox/brave        ║
║              │ open notepad/word/excel/powerpoint    ║
║              │ open calculator/settings/explorer     ║
║              │ open cmd/powershell/task manager      ║
║              │ open vlc/spotify/discord/zoom/vscode  ║
║  WEB         │ open youtube/google/gmail/github etc. ║
║              │ search for [anything]                 ║
║  MOUSE       │ click / right click / double click    ║
║              │ scroll up / scroll down               ║
║              │ type [text]                           ║
║  KEYBOARD    │ press enter/escape/space/tab/delete   ║
║              │ go back / go forward / refresh        ║
║              │ undo / redo / save / select all       ║
║              │ copy / paste / cut / find             ║
║  SYSTEM INFO │ battery / what time / what date       ║
║              │ cpu usage / memory usage / disk space ║
║              │ ip address / wifi / internet speed    ║
║  MEDIA       │ play / pause / next song / skip       ║
║  FILES       │ create folder [name]                  ║
║              │ open desktop/downloads/documents      ║
║              │ empty recycle bin                     ║
║  CONTROL     │ help / stop / exit / quit             ║
╚══════════════════════════════════════════════════════╝
        """
        print(help_lines)
        self.speak(
            "I've printed the full command list in the terminal. "
            "I can open apps, control your system, search the web, "
            "manage files, and much more."
        )

    def stop(self, cmd=""):
        self.speak("Shutting down voice control. Goodbye!")
        self.assistant.running = False
        sys.exit(0)