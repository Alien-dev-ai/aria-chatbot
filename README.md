# Aria 🤖

A terminal-based AI chatbot with persistent memory, built with Python and Groq.

Aria isn't just another chatbot — she remembers your name, your past conversations, and adapts her responses with mood-based color coding. She's part technical assistant, part genz energy, all personality.

## Features

- Persistent Memory — Conversations are saved to memory.json, so Aria remembers who you are and what you've talked about across sessions
- Mood-Based Coloring — Aria's responses are color-coded based on tone (happy, sad, hype, error) using the rich library
- Tech-Focused Personality — Specialized in coding, software engineering, and AI/ML topics, with a genz/casual conversational style
- Memory Management — Use /clear to wipe conversation history and start fresh
- Auto-Trim — Conversation history automatically caps at 50 messages to keep memory.json lightweight
- Multiple Exit Commands — Exit with exit, quit, bye, esc, escape, /exit, or /quit

## Tech Stack

- Python 3.10
- Groq API — LLM inference (Llama 4 Scout model)
- Rich — Terminal UI styling and colored output
- python-dotenv — Environment variable management

## Setup

### 1. Clone the repository

git clone https://github.com/Alien-dev-ai/aria-chatbot.git
cd aria-chatbot

### 2. Create a virtual environment

python3.10 -m venv venv
source venv/bin/activate

### 3. Install dependencies

pip install groq rich python-dotenv

### 4. Set up your API key

Create a .env file in the root directory:

GROQ_API_KEY=your-groq-api-key-here

Get a free API key at console.groq.com

### 5. Run Aria

python chief.py

## Usage

On first run, Aria will ask for your name and remember it going forward.

Aria: Hey Noah! How can I help you today?
Noah: what's a good way to learn Python?
Aria: Start with the fundamentals — variables, loops, functions...

Commands:
- /clear — Wipe memory and start a fresh conversation
- exit, quit, bye, esc, escape — End the session

## Project Structure

aria-chatbot/
├── chief.py          (Main chatbot logic)
├── memory.json        (Stored conversation memory, auto-generated, git-ignored)
├── .env                (API keys, git-ignored)
├── .gitignore
└── README.md

## How It Works

1. On startup, Aria checks for an existing memory.json file. If found, she loads your name and past conversation history.
2. If it's your first time, she asks for your name and saves it.
3. Every message you send is appended to her memory, along with her replies.
4. Only the last 4 messages are sent to the Groq API per request to stay within rate limits, but up to 50 messages are retained in storage.
5. Responses are color-coded based on detected mood/tone keywords before being printed to the terminal.

## Future Improvements

- Switch between Groq and OpenAI models
- Voice input/output support
- Web-based UI
- Multi-user memory profiles
- Better mood detection (sentiment analysis instead of keyword matching)

## Author

Built by Noah Sam Amu (@Alien-dev-ai on GitHub)

---

Aria: part coding assistant, part chaotic genz energy, fully personalized.
