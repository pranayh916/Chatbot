from flask import Flask, render_template, request, jsonify
import re
import random
from datetime import datetime

app = Flask(__name__)

# ---------------------------------------------------------
# RULE-BASED CHATBOT LOGIC
# ---------------------------------------------------------

# Each rule = (regex pattern, list of possible replies)
RULES = [
    (r"\b(hi|hello|hey)\b", [
        "Hi there! 👋 How can I help you today?",
        "Hello! Nice to see you here.",
        "Hey! What's up?"
    ]),
    (r"how are you", [
        "I'm fine, thanks! How about you?",
        "Doing great, just running some Python code!",
    ]),
    (r"\bbye\b|goodbye|see you", [
        "Goodbye! Have a great day! 👋",
        "See you soon! Take care.",
    ]),
    (r"\byour name\b|who are you", [
        "I'm PyBot, a simple rule-based chatbot built with Python and Flask.",
    ]),
    (r"\btime\b", [
        f"The current time is {datetime.now().strftime('%H:%M:%S')}.",
    ]),
    (r"\bdate\b|today", [
        f"Today's date is {datetime.now().strftime('%d-%m-%Y')}.",
    ]),
    (r"\bthank(s| you)\b", [
        "You're welcome! 😊",
        "Anytime! Happy to help.",
    ]),
    (r"\bhelp\b", [
        "You can ask me about: my name, the time, the date, or just say hi/bye!",
    ]),
    (r"\bweather\b", [
        "I can't check live weather yet, but it looks like a great day for coding!",
    ]),
]

DEFAULT_REPLIES = [
    "Hmm, I'm not sure I understand. Can you rephrase that?",
    "I'm just a simple bot — try asking about my name, time, date, or say hello!",
    "Sorry, I didn't get that. Type 'help' to see what I can do.",
]


def get_bot_reply(user_message: str) -> str:
    """Match user input against rules using regex (case-insensitive)."""
    message = user_message.lower().strip()

    if not message:
        return "Please type something so I can respond!"

    for pattern, replies in RULES:
        if re.search(pattern, message):
            return random.choice(replies)

    return random.choice(DEFAULT_REPLIES)


# ---------------------------------------------------------
# ROUTES
# ---------------------------------------------------------

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    user_message = data.get("message", "")
    bot_reply = get_bot_reply(user_message)
    return jsonify({"reply": bot_reply})


if __name__ == "__main__":
    app.run(debug=True)
