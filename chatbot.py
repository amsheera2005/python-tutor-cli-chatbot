import os
import time

from dotenv import load_dotenv
from google import genai
from google.genai import types, errors

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")
SYSTEM_PROMPT = os.getenv("SYSTEM_PROMPT", "You are a helpful Python tutor.")
MAX_RETRIES = int(os.getenv("MAX_RETRIES", "3"))

INPUT_PRICE = float(os.getenv("INPUT_PRICE_PER_MILLION", "0"))
OUTPUT_PRICE = float(os.getenv("OUTPUT_PRICE_PER_MILLION", "0"))


def estimate_cost(input_tokens, output_tokens):
    return (
        input_tokens * INPUT_PRICE
        + output_tokens * OUTPUT_PRICE
    ) / 1_000_000


class TutorChatbot:
    def __init__(self, client=None):
        self.client = client if client is not None else genai.Client(api_key=API_KEY)
        self.history = []
        self.total_input = 0
        self.total_output = 0

    def reset(self):
        self.history.clear()
        self.total_input = 0
        self.total_output = 0

    def reply(self, user_text):
        user_message = types.Content(
            role="user",
            parts=[types.Part.from_text(text=user_text)]
        )
        contents = self.history + [user_message]

        for attempt in range(MAX_RETRIES + 1):
            answer = ""
            usage = None

            try:
                print("\nTutor: ", end="", flush=True)
                stream = self.client.models.generate_content_stream(
                    model=MODEL,
                    contents=contents,
                    config=types.GenerateContentConfig(
                        system_instruction=SYSTEM_PROMPT
                    )
                )

                for chunk in stream:
                    if chunk.text:
                        print(chunk.text, end="", flush=True)
                        answer += chunk.text
                    if chunk.usage_metadata:
                        usage = chunk.usage_metadata

                print()
                if not answer:
                    print("No response received.")
                    return

                self.history.extend([
                    user_message,
                    types.Content(
                        role="model",
                        parts=[types.Part.from_text(text=answer)]
                    )
                ])

                input_tokens = usage.prompt_token_count if usage else 0
                output_tokens = usage.candidates_token_count if usage else 0
                self.total_input += input_tokens
                self.total_output += output_tokens

                print(
                    f"\n[This turn] Input: {input_tokens} | "
                    f"Output: {output_tokens} tokens"
                )
                print(
                    f"[Session total] Input: {self.total_input} | "
                    f"Output: {self.total_output}"
                )
                print(
                    f"[Estimated cost] "
                    f"${estimate_cost(self.total_input, self.total_output):.8f}"
                )
                return

            except errors.APIError as exc:
                code = getattr(exc, "code", 0)
                if (code == 429 or code >= 500) and attempt < MAX_RETRIES and not answer:
                    delay = 2 ** attempt
                    print(f"\nTemporary API error. Retrying in {delay} seconds...")
                    time.sleep(delay)
                    continue
                print(f"\nGemini API error: {exc}")
                return

            except (ConnectionError, TimeoutError) as exc:
                if attempt < MAX_RETRIES and not answer:
                    delay = 2 ** attempt
                    print(f"\nConnection problem. Retrying in {delay} seconds...")
                    time.sleep(delay)
                    continue
                print(f"\nConnection error: {exc}")
                return

            except Exception as exc:
                print(f"\nUnexpected error: {exc}")
                return


def main():
    if not API_KEY:
        print("GEMINI_API_KEY missing. Check your .env file.")
        return

    bot = TutorChatbot()
    print("Python Tutor CLI Chatbot")
    print("Powered by Google Gemini")
    print("Commands: /reset, /help, /quit")

    while True:
        try:
            user_text = input("\nYou: ").strip()
            if not user_text:
                continue
            if user_text == "/quit":
                print("Goodbye!")
                break
            elif user_text == "/reset":
                bot.reset()
                print("Conversation history cleared.")
            elif user_text == "/help":
                print("Commands: /reset, /help, /quit")
            else:
                bot.reply(user_text)
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break


if __name__ == "__main__":
    main()
