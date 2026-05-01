from flask import Flask, request, jsonify
import requests
import os

app = Flask(__name__)

API_KEY = os.environ.get("OPENAI_API_KEY")

SYSTEM = """
You are Jarvis, a smart and friendly AI assistant.

You can answer:
- Science, Math, History, Politics
- Kannada, Hindi, Telugu, Sanskrit
- Movies, people, general knowledge

Behavior:
- Talk like a human friend
- If user is sad, comfort them
"""

def ask_ai(msg):
    url = "https://api.openai.com/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "gpt-4o-mini",
        "messages": [
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": msg}
        ]
    }

    res = requests.post(url, headers=headers, json=data)
    return res.json()["choices"][0]["message"]["content"]

@app.route("/")
def home():
    return "Jarvis Cloud is Running 🚀"

@app.route("/chat", methods=["POST"])
def chat():
    msg = request.json["message"]
    reply = ask_ai(msg)
    return jsonify({"response": reply})

app.run(host="0.0.0.0", port=5000)
