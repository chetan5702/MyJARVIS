"""
╔══════════════════════════════════════════════════════╗
║        WINDOWS VOICE CONTROL SYSTEM v1.0             ║
║        Full Laptop Control via Voice Commands        ║
╚══════════════════════════════════════════════════════╝

HOW TO USE:
  Say your WAKE WORD first (default: "jarvis")
  Then say your command.
  
  Example: "Jarvis open chrome"
           "Jarvis take a screenshot"
           "Jarvis what time is it"
           "Jarvis volume up"
"""

import speech_recognition as sr
import pyttsx3
import time
import sys
import threading
from commands import CommandHandler


class VoiceAssistant:
    def __init__(self):
        print("\n" + "="*55)
        print("   WINDOWS VOICE CONTROL SYSTEM - Starting Up...")
        print("="*55)

        # ── Text-to-Speech Engine ──
        self.engine = pyttsx3.init()
        self.engine.setProperty("rate", 160)
        self.engine.setProperty("volume", 1.0)

        # Use a natural-sounding voice if available
        voices = self.engine.getProperty("voices")
        for v in voices:
            if "zira" in v.name.lower() or "female" in v.name.lower():
                self.engine.setProperty("voice", v.id)
                break

        # ── Speech Recognizer ──
        self.recognizer = sr.Recognizer()
        self.recognizer.pause_threshold = 0.8
        self.recognizer.energy_threshold = 300
        self.recognizer.dynamic_energy_threshold = True

        # ── Command Handler ──
        self.handler = CommandHandler(self)

        # ── State ──
        self.running = False
        self.wake_word = "jarvis"   # ← Change this to any word you like

        print(f"   Wake Word   : '{self.wake_word.upper()}'")
        print(f"   Say 'help'  : List all commands")
        print(f"   Say 'stop'  : Exit the program")
        print("="*55 + "\n")

    # ──────────────────────────────────────────
    #  SPEAK
    # ──────────────────────────────────────────
    def speak(self, text: str):
        """Say something out loud and print it."""
        print(f"  🤖 : {text}")
        try:
            self.engine.say(text)
            self.engine.runAndWait()
        except Exception as exc:
            print(f"  ⚠️  Speech engine error: {exc}")

    # ──────────────────────────────────────────
    #  LISTEN
    # ──────────────────────────────────────────
    def listen(self, timeout: int = 6, phrase_limit: int = 12) -> str:
        """Listen for a spoken command and return it as text."""
        try:
            with sr.Microphone() as source:
                self.recognizer.adjust_for_ambient_noise(source, duration=0.3)
                print("  🎤  Listening...", end="\r")
                audio = self.recognizer.listen(
                    source,
                    timeout=timeout,
                    phrase_time_limit=phrase_limit
                )
            text = self.recognizer.recognize_google(audio).lower().strip()
            print(f"  👤  You said : '{text}'")
            return text

        except sr.WaitTimeoutError:
            print("  ⏱   (no speech detected)    ", end="\r")
            return ""
        except sr.UnknownValueError:
            print("  ❓  (could not understand)   ", end="\r")
            return ""
        except sr.RequestError as e:
            print(f"  ⚠️  Speech service error: {e}")
            self.speak("Speech service error. Check your internet connection.")
            return ""
        except OSError as exc:
            print(f"  ⚠️  Microphone error: {exc}")
            self.speak("Microphone error detected. Please check your microphone and try again.")
            return ""
        except Exception as exc:
            print(f"  ⚠️  Listening error: {exc}")
            return ""

    # ──────────────────────────────────────────
    #  MAIN LOOP
    # ──────────────────────────────────────────
    def run(self):
        self.running = True
        self.speak(
            f"Voice control system is ready. "
            f"Say {self.wake_word} followed by your command."
        )

        while self.running:
            try:
                raw = self.listen()

                if not raw:
                    continue

                # ── Wake-word detection ──
                if self.wake_word in raw:
                    command = raw.replace(self.wake_word, "").strip()

                    if command:
                        self.handler.execute(command)
                    else:
                        self.speak("Yes? What do you need?")
                        follow_up = self.listen(timeout=8)
                        if follow_up:
                            self.handler.execute(follow_up)

            except KeyboardInterrupt:
                print("\n\n  [Ctrl+C detected — shutting down]\n")
                self.speak("Shutting down. Goodbye!")
                self.running = False
                sys.exit(0)

            except Exception as e:
                print(f"  ⚠️  Unexpected error: {e}")
                time.sleep(0.5)


# ──────────────────────────────────────────
#  ENTRY POINT
# ──────────────────────────────────────────
if __name__ == "__main__":
    assistant = VoiceAssistant()
    assistant.run()