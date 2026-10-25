# Wellbeing Companion

A small command-line wellbeing reflection companion built with Python and the Gemini API.

It can offer supportive conversation, but it is not a therapist, medical professional, or crisis service. If someone is in immediate danger, contact local emergency services or a trusted person.

## Setup

Use Python 3.11 or newer, then run these commands in this folder:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

The program asks for your Gemini API key with hidden input. It does not save the key in the project files. Type `quit` to end the conversation.

Messages you type are sent to the Gemini API. Avoid entering highly sensitive personal information.
