# PRANIT JARVIS AI

A beginner-friendly Windows desktop assistant starter project.

## Features
- Speaks replies using an installed Windows voice (voice choice depends on Windows).
- Keyboard commands for time, date, opening common websites, Notepad, and web searches.
- Optional AI question answering through the OpenAI API.

## Requirements
- Windows 10/11
- Python 3.10 or newer
- Internet connection for web searches and optional AI answers

## Install
1. Extract this ZIP.
2. Double-click `setup.bat` (or run `py -m pip install -r requirements.txt` in Command Prompt).
3. Double-click `run.bat` (or run `py main.py`).

## Commands
- `time`
- `date`
- `open youtube`
- `open google`
- `open github`
- `open notepad`
- `search for <topic>`
- `ask <question>`
- `exit`

## Optional AI setup
AI is optional. A ChatGPT subscription does not include API credits; API usage is billed separately.
If you choose to use the OpenAI API:
1. Create an API key in your OpenAI developer account.
2. Copy `.env.example` to a file named `.env`.
3. Put your key after `OPENAI_API_KEY=` in `.env`.
4. Do not upload `.env` to GitHub. It is excluded by `.gitignore`.

The starter app reads environment variables. To load `.env`, install `python-dotenv`
and add `from dotenv import load_dotenv; load_dotenv()` near the top of `main.py`.
Alternatively, set `OPENAI_API_KEY` in Windows environment variables before running.

## Safety and limitations
- This is a starter assistant, not the full Iron Man JARVIS.
- It does not secretly monitor the microphone or control the whole computer.
- It only runs the commands explicitly listed in `main.py`.
- Voice input / wake-word listening and direct ChatGPT account integration are not included yet.
- Never commit API keys, passwords, or private information to a public repository.
