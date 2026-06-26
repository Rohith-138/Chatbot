# 🤖 Task 4 – Basic Rule-Based Chatbot

A simple Python chatbot that responds to user input using a keyword-matching rule engine — no machine learning, no APIs, just clean logic.

---

## 📋 Description

PyBot reads the user's message, scans it for known keywords, and returns a matching predefined reply. If no keyword matches, it gives a friendly fallback. The loop continues until the user types a goodbye phrase.

---

## 🧠 Key Concepts Used

| Concept | Usage |
|---|---|
| `if-elif` | Keyword matching logic (via dictionary + `any()`) |
| `functions` | `get_response()`, `is_exit()`, `chat()` — each with a single responsibility |
| `loops` | `while True` loop keeps conversation going until exit |
| `input/output` | `input()` reads user messages; `print()` shows bot replies |

---

## 🗂 File Structure

```
task4_chatbot/
├── chatbot.py      ← Main chatbot script
├── README.md       ← This file
└── output.txt      ← Sample conversation transcript
```

---

## ▶️ How to Run

**Requirements:** Python 3.x (no external libraries needed)

```bash
python chatbot.py
```

---

## 💬 Supported Topics / Keywords

| Keywords | Bot Responds With |
|---|---|
| hello, hi, hey | Greeting |
| how are you | Status response |
| what is your name | Bot introduction |
| help, commands | Lists capabilities |
| joke, funny | Tells a joke |
| time, date | Time disclaimer |
| weather | Weather disclaimer |
| thank you, thanks | Acknowledgement |
| sad, feeling down | Encouragement |
| happy, awesome, great | Celebrates with you |
| python, coding | Python enthusiasm |
| bye, exit, quit | Exits the chat |

---

## 🧩 How It Works

```python
# Simplified logic
RULES = {
    ("hello", "hi", "hey"): "Hi there! I'm PyBot.",
    ("how are you",): "I'm running perfectly!",
    ...
}

def get_response(user_input):
    for keywords, reply in RULES.items():
        if any(kw in user_input.lower() for kw in keywords):
            return reply
    return "I'm not sure how to answer that."
```

---

## 💡 Sample Conversation

```
==================================================
   🤖  Welcome to PyBot!
   Type 'bye' or 'exit' to quit.
==================================================

You: hello
PyBot: Hi there! I'm PyBot. How can I help you today? 😊

You: tell me a joke
PyBot: Why do Python programmers wear glasses? Because they can't C! 🤓

You: bye
PyBot: Goodbye! It was nice chatting with you. Come back soon! 👋
```
