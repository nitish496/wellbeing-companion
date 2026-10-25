from getpass import getpass
from google import genai
from google.genai import types

# These instructions guide how the companion responds.
SYSTEM_GUIDE = """
You are a supportive wellbeing companion, not a therapist.
Listen kindly, ask one gentle question at a time, and do not diagnose.
If someone is in immediate danger, tell them to contact emergency services or a trusted person.
"""

# getpass hides the key while it is being typed.
api_key = getpass("Enter your Gemini API key (input hidden): ")
client = genai.Client(api_key=api_key)

print("Wellbeing Companion")
print("Type 'quit' when you want to stop.\n")

# Repeat the chat until the user types quit.
while True:
    message = input("You: ")

    if message.lower() == "quit":
        print("Goodbye.")
        break

    # Send the user's message and our instructions to Gemini.
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=message,
        config=types.GenerateContentConfig(system_instruction=SYSTEM_GUIDE),
    )

    print("Companion:", response.text)
    print()
