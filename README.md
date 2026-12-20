# Python Tutor CLI Chatbot

A command-line Python tutor powered by Google's Gemini API. It streams answers as they are generated and keeps earlier messages in the current conversation so users can ask follow-up questions.

## Features

- Multi-turn conversation history
- Configurable system prompt and Gemini model
- Live streaming responses
- Input and output token usage display
- Configurable API cost estimation
- `/reset`, `/help`, and `/quit` commands
- Retry handling for rate limits, temporary server errors, connection failures, and timeouts
- Unit tests using Python's built-in `unittest` framework

## Requirements

- Python 3.10 or later
- A Gemini API key from Google AI Studio

## Setup

1. Clone or download this repository.
2. Open a terminal in the project folder.
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create your local environment file:

   **Windows PowerShell**

   ```powershell
   Copy-Item .env.example .env
   ```

   **macOS/Linux**

   ```bash
   cp .env.example .env
   ```

5. Open `.env` and replace `your_gemini_api_key_here` with your own Gemini API key. Never commit or share `.env`.

## Configuration

The `.env` file supports these settings:

| Variable | Purpose | Default |
|---|---|---|
| `GEMINI_API_KEY` | Your Gemini API key | Required |
| `GEMINI_MODEL` | Gemini model name | `gemini-3.5-flash-lite` |
| `SYSTEM_PROMPT` | Tutor instructions | `You are a helpful Python tutor.` |
| `MAX_RETRIES` | Maximum retry attempts | `3` |
| `INPUT_PRICE_PER_MILLION` | Input price per million tokens, in USD | `0` |
| `OUTPUT_PRICE_PER_MILLION` | Output price per million tokens, in USD | `0` |

The default zero prices make the displayed estimate `$0.00`; this is a configurable estimate, not a guarantee that API usage is free. Gemini free-tier access and quotas depend on Google's current terms and limits. Set the price variables to the applicable rates if you use paid billing.

## Run

```bash
python chatbot.py
```

Example commands inside the chatbot:

```text
/reset  Clear conversation history and session token totals
/help   Show available commands
/quit   Exit the chatbot
```

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Screenshots

These are genuine terminal screenshots captured while running the chatbot:

### Chat and follow-up conversation

![Chat session 1](screenshots/chat-session-1.webp)

![Chat session 2](screenshots/chat-session-2.webp)

![Chat session 3](screenshots/chat-session-3.webp)

### Reset command

![Reset command](screenshots/reset-command.webp)

## Technologies

- Python
- Google Gemini API (`google-genai`)
- `python-dotenv`
- `unittest`
