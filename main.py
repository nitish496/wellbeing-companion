from getpass import getpass
from google import genai
from google.genai import types

# These instructions guide how the companion responds.
SYSTEM_GUIDE = """
You are a supportive wellbeing companion, not a therapist.
Listen kindly, ask one gentle question at a time, and do not diagnose.
If someone is in immediate danger, tell them to contact emergency services or a trusted person.
"""

# Shown when Gemini gives no reply, so the user is never left with nothing.
SAFETY_NOTE = (
    "If you or someone else is in immediate danger, "
    "contact local emergency services or a trusted person."
)


def main():
    # getpass hides the key while it is being typed.
    api_key = getpass("Enter your Gemini API key (input hidden): ").strip()
    if not api_key:
        print("No API key entered. Run the program again when you have one.")
        return

    client = genai.Client(api_key=api_key)

    # A chat remembers earlier messages, so replies can follow the conversation.
    chat = client.chats.create(
        model="gemini-3.5-flash-lite",
        config=types.GenerateContentConfig(system_instruction=SYSTEM_GUIDE),
    )

    print("Wellbeing Companion")
    print("Type 'quit' when you want to stop.\n")

    # Repeat the chat until the user types quit.
    while True:
        # strip() removes spaces from both ends, so " quit " works too.
        message = input("You: ").strip()

        if message.lower() == "quit":
            print("Goodbye.")
            break

        # Nothing was typed, so ask again instead of sending a blank message.
        if not message:
            continue

        # Sending can fail, for example with a wrong key or no internet.
        try:
            response = chat.send_message(message)
        except Exception as error:
            print("Sorry, I could not get a reply. Check your API key and internet connection.")
            print("Details:", error)
            print(SAFETY_NOTE)
            print()
            continue

        # Gemini can return no text, for example when it blocks a message.
        if response.text:
            print("Companion:", response.text)
        else:
            print("Sorry, Gemini did not return a reply to that message.")
            print(SAFETY_NOTE)
        print()


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        # Ctrl-C or Ctrl-D also ends the chat politely.
        print("\nGoodbye.")
