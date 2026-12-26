import os
import platform
import subprocess
import webbrowser
from datetime import datetime
from pathlib import Path

try:
    import pyttsx3
except ImportError:
    pyttsx3 = None

try:
    from openai import OpenAI
except ImportError:
    OpenAI = None


APP_NAME = "PRANIT JARVIS"


def speak(text):
    print(f"\n{APP_NAME}: {text}\n")
    if pyttsx3:
        try:
            engine = pyttsx3.init()
            # Select a male-sounding installed Windows voice when available.
            voices = engine.getProperty("voices")
            for voice in voices:
                description = f"{voice.name} {voice.id}".lower()
                if any(word in description for word in ("david", "mark", "male")):
                    engine.setProperty("voice", voice.id)
                    break
            engine.setProperty("rate", 175)
            engine.say(text)
            engine.runAndWait()
        except Exception:
            pass


def ask_ai(prompt):
    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    if not api_key:
        return ("AI chat is not configured yet. You can still use my laptop commands. "
                "For AI answers, add your own OpenAI API key to a local .env file. "
                "API usage may cost money and is separate from a ChatGPT subscription.")
    if OpenAI is None:
        return "The OpenAI package is missing. Run: py -m pip install -r requirements.txt"
    try:
        client = OpenAI(api_key=api_key)
        response = client.responses.create(
            model=os.getenv("OPENAI_MODEL", "gpt-4.1-mini"),
            input=prompt
        )
        return response.output_text
    except Exception as exc:
        return f"I couldn't reach the AI service: {exc}"


def handle_command(command):
    text = command.lower().strip()

    if text in {"exit", "quit", "stop", "goodbye"}:
        speak("Shutting down. Goodbye.")
        return False

    if "time" in text:
        speak("The time is " + datetime.now().strftime("%I:%M %p"))
    elif "date" in text:
        speak("Today is " + datetime.now().strftime("%A, %d %B %Y"))
    elif "open youtube" in text:
        webbrowser.open("https://www.youtube.com")
        speak("Opening YouTube.")
    elif "open google" in text:
        webbrowser.open("https://www.google.com")
        speak("Opening Google.")
    elif "open github" in text:
        webbrowser.open("https://github.com")
        speak("Opening GitHub.")
    elif "open notepad" in text and platform.system() == "Windows":
        subprocess.Popen(["notepad.exe"])
        speak("Opening Notepad.")
    elif text.startswith("search for "):
        query = command[11:].strip()
        webbrowser.open("https://www.google.com/search?q=" + query.replace(" ", "+"))
        speak("Searching the web.")
    elif text.startswith("ask "):
        speak(ask_ai(command[4:].strip()))
    else:
        speak("I don't know that laptop command yet. Try 'help' or start with 'ask'." )
    return True


def main():
    speak("Hello. I am Pranit Jarvis. Your assistant is ready.")
    print("Commands: time | date | open YouTube | open Google | open GitHub")
    print("          open Notepad | search for <topic> | ask <question> | exit")
    print("Tip: Type 'ask' before a question to send it to the optional AI service.")
    while True:
        try:
            command = input("You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print()
            speak("Goodbye.")
            break
        if command and not handle_command(command):
            break


if __name__ == "__main__":
    main()
