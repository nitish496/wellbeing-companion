# 💬 Wellbeing Companion

**A small, beginner-built AI companion for a gentle check-in.** Built in Python with Gemini, one understandable step at a time.

It listens, responds supportively, and stays in the conversation until you type `quit`. It remembers what you said earlier in the same chat, and forgets it when the chat ends.

## What it does

- Asks you to enter a message and sends it to Gemini.
- Uses a short guide to encourage kind, reflective replies.
- Hides your Gemini API key while you type it and does not save the key in the project.
- Keeps the code small enough to explore and learn from.

## Run it

Use Python 3.11 or newer. In a terminal opened in this folder, run:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

When asked, type your Gemini API key. The input is hidden. Type `quit` (or press Ctrl-C) to end the chat.

To run the tests, which use a fake Gemini and need no key:

```bash
python -m unittest
```

## A note on wellbeing and privacy

This is a learning project, not a therapist, medical professional, or crisis service. It cannot diagnose or replace professional care. If you or someone else is in immediate danger, contact local emergency services or a trusted person.

Messages you enter, along with the earlier messages in the same chat, are sent to the Gemini API to generate replies. Avoid sharing highly sensitive personal information. The API key is requested at runtime and is not written to the source files.

## Project files

- `main.py` — the chat loop and Gemini request
- `test_main.py` — tests for the chat loop
- `requirements.txt` — the Python package needed to run it
- `.gitignore` — keeps virtual environments and local secret files out of Git
