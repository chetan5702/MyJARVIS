# 🎤 Windows Voice Control System

Control your **entire Windows laptop** using just your voice.

> Note: This project is designed for **Windows 10/11** and uses Windows system commands.

---

## ⚡ Quick Start

**Step 1** — Install Python (if you haven't already)
→ https://www.python.org/downloads/
→ ✅ Check **"Add Python to PATH"** during install

**Step 2** — Install dependencies
→ Double-click **`INSTALL.bat`**

**Step 3** — Run the assistant
→ Double-click **`RUN.bat`**

**Step 4** — Start talking!
→ Say **"Jarvis"** + your command

> Tip: Use a microphone and stay close to the mic for best accuracy.

---

## 🗣️ How to Use

Always say the **wake word first**, then your command:

```
"Jarvis open chrome"
"Jarvis take a screenshot"
"Jarvis volume up"
"Jarvis search for python tutorials"
"Jarvis what time is it"
"Jarvis battery status"
"Jarvis lock screen"
```

---

## 📋 All Voice Commands

### 🔴 Power Control
| Say | Action |
|-----|--------|
| Jarvis shut down | Shutdown PC (10s delay) |
| Jarvis restart | Restart PC |
| Jarvis lock screen | Lock your screen |
| Jarvis sleep | Put PC to sleep |
| Jarvis hibernate | Hibernate PC |
| Jarvis log out | Log out of Windows |
| Jarvis cancel shutdown | Cancel a pending shutdown |

### 🔊 Volume & Brightness
| Say | Action |
|-----|--------|
| Jarvis volume up | Increase volume |
| Jarvis volume down | Decrease volume |
| Jarvis mute | Toggle mute |
| Jarvis brightness up | Increase screen brightness |
| Jarvis brightness down | Decrease screen brightness |

### 🖥️ Window Management
| Say | Action |
|-----|--------|
| Jarvis minimize | Minimize window |
| Jarvis maximize | Maximize window |
| Jarvis close window | Close current window (Alt+F4) |
| Jarvis close tab | Close current tab (Ctrl+W) |
| Jarvis switch window | Switch windows (Alt+Tab) |
| Jarvis switch tab | Switch browser tabs |
| Jarvis new tab | Open new tab |
| Jarvis full screen | Toggle full screen |
| Jarvis show desktop | Show desktop |
| Jarvis snap left | Snap window to left |
| Jarvis snap right | Snap window to right |

### 📱 Open Applications
| Say | Action |
|-----|--------|
| Jarvis open chrome | Open Google Chrome |
| Jarvis open edge | Open Microsoft Edge |
| Jarvis open firefox | Open Firefox |
| Jarvis open notepad | Open Notepad |
| Jarvis open calculator | Open Calculator |
| Jarvis open word | Open Microsoft Word |
| Jarvis open excel | Open Microsoft Excel |
| Jarvis open powerpoint | Open PowerPoint |
| Jarvis open settings | Open Windows Settings |
| Jarvis open file explorer | Open File Explorer |
| Jarvis open task manager | Open Task Manager |
| Jarvis open control panel | Open Control Panel |
| Jarvis open cmd | Open Command Prompt |
| Jarvis open powershell | Open PowerShell |
| Jarvis open paint | Open MS Paint |
| Jarvis open spotify | Open Spotify |
| Jarvis open discord | Open Discord |
| Jarvis open vs code | Open Visual Studio Code |
| Jarvis open zoom | Open Zoom |
| Jarvis open [any app] | Try to open any application |

### 🌐 Web & Search
| Say | Action |
|-----|--------|
| Jarvis search for [query] | Google search |
| Jarvis open youtube | Open YouTube |
| Jarvis open gmail | Open Gmail |
| Jarvis open github | Open GitHub |
| Jarvis open netflix | Open Netflix |
| Jarvis open whatsapp | Open WhatsApp Web |
| Jarvis open amazon | Open Amazon |

### 🖱️ Mouse & Keyboard
| Say | Action |
|-----|--------|
| Jarvis click | Left click |
| Jarvis right click | Right click |
| Jarvis double click | Double click |
| Jarvis scroll up | Scroll up |
| Jarvis scroll down | Scroll down |
| Jarvis type [text] | Type the text |
| Jarvis press enter | Press Enter key |
| Jarvis press escape | Press Escape |
| Jarvis undo | Ctrl+Z |
| Jarvis redo | Ctrl+Y |
| Jarvis save | Ctrl+S |
| Jarvis copy | Copy (Ctrl+C) |
| Jarvis paste | Paste (Ctrl+V) |
| Jarvis cut | Cut (Ctrl+X) |
| Jarvis select all | Select all (Ctrl+A) |
| Jarvis refresh | Refresh (F5) |
| Jarvis go back | Go back |
| Jarvis go forward | Go forward |
| Jarvis zoom in | Zoom in |
| Jarvis zoom out | Zoom out |

### ℹ️ System Information
| Say | Action |
|-----|--------|
| Jarvis battery | Check battery % |
| Jarvis what time | Tell you the time |
| Jarvis what date | Tell you today's date |
| Jarvis cpu usage | CPU usage % |
| Jarvis memory usage | RAM usage |
| Jarvis disk space | Free disk space |
| Jarvis ip address | Your IP address |
| Jarvis wifi | WiFi network name |
| Jarvis internet speed | Check connectivity |

### 📁 Files & Folders
| Say | Action |
|-----|--------|
| Jarvis create folder [name] | Create folder on Desktop |
| Jarvis open desktop | Open Desktop folder |
| Jarvis open downloads | Open Downloads folder |
| Jarvis open documents | Open Documents folder |
| Jarvis empty recycle bin | Empty Recycle Bin |

### 📸 Screenshot
| Say | Action |
|-----|--------|
| Jarvis take screenshot | Save screenshot to Desktop |

### 🎵 Media Keys
| Say | Action |
|-----|--------|
| Jarvis play | Play/Pause media |
| Jarvis pause | Play/Pause media |
| Jarvis next song | Next track |
| Jarvis previous song | Previous track |

### 🛠️ Control
| Say | Action |
|-----|--------|
| Jarvis help | Show command list |
| Jarvis stop | Quit the assistant |

---

## 🔧 Customization

### Change Wake Word
Open `main.py` and change:
```python
self.wake_word = "jarvis"   # ← Change to anything you like
```
e.g., `"computer"`, `"hey"`, `"boss"`, your name, etc.

### Add Your Own Commands
Open `commands.py` and add to `self.command_map`:
```python
("open my project", self.open_my_project),
```
Then add the method:
```python
def open_my_project(self, cmd=""):
    subprocess.Popen(["explorer.exe", r"C:\Users\You\MyProject"])
    self.speak("Opening your project folder.")
```

---

## 🚀 Upgrading to Full AI Agent

To make the assistant **see your screen** and handle complex tasks intelligently:

1. Get a **Claude API key** from: https://console.anthropic.com
2. Get a **free key** (has a generous free tier)
3. Contact me to upgrade the code to AI-powered mode!

---

## ❓ Troubleshooting

**Microphone not working?**
→ Check Windows Settings → Privacy → Microphone → Allow apps

**"PyAudio not found" error?**
→ Run INSTALL.bat again, or manually: `pip install pyaudio`

**Commands not recognized?**
→ Speak clearly and ensure your microphone is working
→ Reduce background noise

**"Speech service unavailable"?**
→ Check your internet connection (Google Speech Recognition requires internet)