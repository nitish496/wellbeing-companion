# Wellbeing Companion

**A small terminal chat for a reflective check-in.**

This Python learning project sends what you type to Gemini and displays a brief reply. The prompt asks the model to listen and ask one question at a time.

`Python` · `Gemini` · `Terminal app`

## Try it

Use Python 3.11 or newer and a Gemini API key.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

The app hides the API key while you type it. Type `quit` or press Ctrl-C to leave the chat. It remembers what you said earlier in the same chat and forgets it when the chat ends. Each message is sent to Google Gemini along with the earlier ones, so use an example you are comfortable sharing while testing.

To run the tests, which use a fake Gemini and need no key:

```sh
python -m unittest
```

This is a learning project for general reflection. For medical or crisis support, contact an appropriate professional or local emergency service.

[Chat loop](main.py) · [Dependencies](requirements.txt) · [MIT license](LICENSE)
