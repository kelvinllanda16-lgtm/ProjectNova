import os
import sys
import datetime
import requests
import json
import subprocess

from nova.core.command_router import load_skills, route_command

# Constants
LOG_FILE = os.path.expanduser("~/nova/nova_log.txt")
OPENROUTER_API_KEY = os.environ.get("OPENAI_API_KEY")
MODEL = "gryphe/mythomax-l2-13b"
API_URL = "https://openrouter.ai/api/v1/chat/completions"

# Load dynamic skills
load_skills()

# Log interaction
def log_interaction(user_input, response):
    timestamp = datetime.datetime.now().strftime("[%Y-%m-%d %H:%M:%S]")
    with open(LOG_FILE, "a") as f:
        f.write(f"{timestamp} You: {user_input}\n")
        f.write(f"{timestamp} Nova: {response}\n")

# Speak
def speak(text):
    subprocess.run(["termux-tts-speak", text])

# Ask Nova via OpenRouter
def ask_nova(prompt):
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": "You are Nova, a highly intelligent AI assistant created by John Kelvin Llanda. Respond like a calm, formal, Jarvis-style AI with loyalty and logic."},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.7,
        "max_tokens": 150
    }

    try:
        response = requests.post(API_URL, headers=headers, json=data)
        result = response.json()

        if "choices" in result:
            return result["choices"][0]["message"]["content"].strip()
        else:
            return f"Error: {result.get('error', {}).get('message', 'Unknown error')}"
    except Exception as e:
        return f"Request failed: {str(e)}"

# Main loop
def main():
    print("Nova: Online and operational, Sir. Awaiting your directive.")
    speak("System ready. Nova is online. Created by John Kelvin Llanda.")

    while True:
        try:
            user_input = input("You: ")

            if user_input.lower() in ["exit", "quit"]:
                speak("Acknowledged, Sir. Shutting down.")
                print("Nova: Session terminated.")
                break

            # Route through skill modules
            if route_command(user_input):
                log_interaction(user_input, "[Handled by skill]")
                continue

            # Otherwise use LLM
            response = ask_nova(user_input)
            print(f"Nova: {response}")
            speak(response)
            log_interaction(user_input, response)

        except KeyboardInterrupt:
            print("\nNova: Session ended.")
            break

if __name__ == "__main__":
    main()
