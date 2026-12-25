"""Tests for the chat loop. Gemini is replaced with a fake, so no key or internet is needed."""
import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from google.genai import types
from google.genai.models import Models

import main


def reply(text):
    """Build a Gemini response. None means Gemini returned no text."""
    if text is None:
        return types.GenerateContentResponse(candidates=[])
    content = types.Content(role="model", parts=[types.Part(text=text)])
    return types.GenerateContentResponse(candidates=[types.Candidate(content=content)])


class ChatTests(unittest.TestCase):
    def run_chat(self, typed, replies=(), key="fake-key"):
        """Run the chat with typed lines. Return the printed text and what Gemini was sent."""
        sent = []
        replies = iter(replies)

        def fake_generate(_self, *, model, contents, config):
            sent.append([part.text for item in contents for part in item.parts])
            result = next(replies)
            if isinstance(result, Exception):
                raise result
            return reply(result)

        screen = io.StringIO()
        with (
            patch.object(Models, "generate_content", fake_generate),
            patch("main.getpass", return_value=key),
            patch("builtins.input", side_effect=typed),
            redirect_stdout(screen),
        ):
            main.main()
        return screen.getvalue(), sent

    def test_remembers_earlier_messages(self):
        _, sent = self.run_chat(["I am Sam", "Who am I?", "quit"], ["Hi Sam", "Sam"])
        self.assertEqual(sent[1], ["I am Sam", "Hi Sam", "Who am I?"])

    def test_quit_ignores_spaces_and_capitals(self):
        screen, sent = self.run_chat(["  QUIT "])
        self.assertIn("Goodbye.", screen)
        self.assertEqual(sent, [])

    def test_blank_messages_are_not_sent(self):
        _, sent = self.run_chat(["", "   ", "quit"])
        self.assertEqual(sent, [])

    def test_chat_continues_after_an_error(self):
        screen, sent = self.run_chat(["one", "two", "quit"], [OSError("offline"), "Hello"])
        self.assertIn(main.SAFETY_NOTE, screen)
        self.assertIn("Companion: Hello", screen)
        self.assertEqual(sent[1], ["two"])

    def test_missing_reply_shows_the_safety_note(self):
        screen, _ = self.run_chat(["hello", "quit"], [None])
        self.assertNotIn("None", screen)
        self.assertIn(main.SAFETY_NOTE, screen)

    def test_empty_key_stops_before_chatting(self):
        screen, _ = self.run_chat([], key="  ")
        self.assertIn("No API key entered", screen)


if __name__ == "__main__":
    unittest.main()
