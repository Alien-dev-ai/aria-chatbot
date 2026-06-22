import os
import json
from dotenv import load_dotenv
from groq import Groq
from rich.console import Console
from rich.prompt import Prompt

load_dotenv()

console = Console()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

MEMORY_FILE = "memory.json"

def detect_mood_color(reply):
    reply_lower = reply.lower()
    if any(word in reply_lower for word in ["sad","sorry","unfortunately","rip","lost"]):
        return "blue"
    elif any(word in reply_lower for word in["lmoa","lol","fire","let's go","hype"]):
        return "magenta"
    elif any(word in reply_lower for word in  ["error","wrong","issue","problem"]):
        return "red"
    else:
        return "cyan"

def load_memory():
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "r") as f:
            return json.load(f)
    return {"bot_name": "Aria", "user_name": "", "history": []}

def save_memory(memory):
    with open(MEMORY_FILE, "w") as f:
        json.dump(memory, f, indent=2)

def chat(memory, user_input):
    memory["history"].append({"role": "user", "content": user_input})

    messages = [
        {"role": "system", "content": f"You are {memory['bot_name']}, a Matured,technical,Emmotional,Cool,Swaggy,Genz assistant specialized in coding, software engineering, and AI Engineering. The user's name is {memory['user_name']}. Give clear, accurate, and concise answers — code examples when relevant. Do not Avoid small talks rather engage in topics that are prior to your prompt and stay focused on tech topics. If the topic isn't a technical/coding/Ai related topic, keep the conversation under 1-2 sentences. Use conversation history naturally without mentioning that you're reading from memory.Make sure you keep conversation calm and cool do not be too technical.Do not say anything technical except asked such.Make some little jokes to keep conversations lively.Also sound matured but not too serious."}
    ] + memory["history"][-4:]
    
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=messages
    )

    reply = response.choices[0].message.content
    memory["history"].append({"role": "assistant", "content": reply})

    if len(memory["history"]) > 50:
        memory["history"] = memory["history"][-50:]
        
    save_memory(memory)
    return reply

def main():
    memory = load_memory()

    if not memory["user_name"]:
        memory["user_name"] = Prompt.ask("[bold green]What's your name?[/]")
        save_memory(memory)

    console.print(f"\n[bold cyan]{memory['bot_name']}:[/] Hey {memory['user_name']}! How can I help you today?\n")

    while True:
        user_input = Prompt.ask(f"[bold yellow]{memory['user_name']}[/]")

        if user_input.lower() in ["exit", "quit", "bye", "esc", "escape", "/exit", "/quit"]:
            console.print(f"[bold cyan]{memory['bot_name']}:[/] Goodbye! 👋")
            break

        if user_input.lower() == "/clear":
            memory["history"] = []
            save_memory(memory)
            console.print(f"[bold red]{memory['bot_name']}:[/] Memory wiped! Starting fresh 🧹\n")
            continue

        reply = chat(memory, user_input)
        color = detect_mood_color(reply)
        console.print(f"\n[bold {color}]{memory['bot_name']}:[/] {reply}\n")

if __name__ == "__main__":
    main()