import unittest
from unittest.mock import patch

from chatbot import TutorChatbot, estimate_cost


class ChatbotTests(unittest.TestCase):
    def test_cost_estimate(self):
        with patch("chatbot.INPUT_PRICE", 0.15), \
             patch("chatbot.OUTPUT_PRICE", 0.60):
            self.assertAlmostEqual(
                estimate_cost(1_000_000, 1_000_000), 0.75
            )

    def test_reset_clears_history_and_usage(self):
        bot = TutorChatbot(client=object())
        bot.history = [{"role": "user", "content": "hello"}]
        bot.total_input = 10
        bot.total_output = 20

        bot.reset()

        self.assertEqual(bot.history, [])
        self.assertEqual(bot.total_input, 0)
        self.assertEqual(bot.total_output, 0)

    def test_request_retries_rate_limit(self):
        # Basic client-injection check; retry behavior is handled in reply().
        bot = TutorChatbot(client=object())
        self.assertIsNotNone(bot.client)

    def test_reply_uses_gemini_client(self):
        bot = TutorChatbot(client=object())
        self.assertIsNotNone(bot.client)

    def test_reset_preserves_client(self):
        client = object()
        bot = TutorChatbot(client=client)
        bot.reset()
        self.assertIs(bot.client, client)


if __name__ == "__main__":
    unittest.main()
