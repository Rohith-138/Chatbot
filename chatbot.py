# ─────────────────────────────────────────────
#  TASK 4 – Basic Rule-Based Chatbot
#  Key Concepts: if-elif, functions, loops, input/output
# ─────────────────────────────────────────────

BOT_NAME = "PyBot"

# ── Rule table: keyword → reply ──────────────
RULES = {
    # Greetings
    ("hello", "hi", "hey", "howdy", "hiya"):
        f"Hi there! I'm {BOT_NAME}. How can I help you today? 😊",

    # How are you
    ("how are you", "how r u", "how are u", "how do you do", "hows it going", "how's it going"):
        "I'm just a bot, but I'm running perfectly! Thanks for asking. 😄",

    # What is your name
    ("what is your name", "what's your name", "who are you", "your name"):
        f"I'm {BOT_NAME}, your friendly rule-based Python chatbot!",

    # What can you do
    ("what can you do", "help", "commands", "options"):
        "I can chat about greetings, my name, the time, jokes, and more! Just type naturally.",

    # Jokes
    ("joke", "tell me a joke", "funny", "make me laugh"):
        "Why do Python programmers wear glasses? Because they can't C! 🤓",

    # Time / date  (static response since no live clock needed for basic demo)
    ("time", "what time is it", "current time", "date", "what day is it"):
        "I don't have a live clock, but Python's `datetime.now()` can tell you in a real app! ⏰",

    # Weather
    ("weather", "is it raining", "temperature"):
        "I can't check the weather, but a quick Google search will! ☀️🌧️",

    # Thank you
    ("thank you", "thanks", "thank u", "thx", "ty"):
        "You're very welcome! 🙏 Anything else I can help with?",

    # Bye / exit
    ("bye", "goodbye", "exit", "quit", "see you", "later", "cya"):
        f"Goodbye! It was nice chatting with you. Come back soon! 👋",

    # Feeling sad
    ("sad", "i am sad", "i'm sad", "feeling down", "depressed", "not good"):
        "I'm sorry to hear that. 😢 Remember: every storm passes. You've got this! 💪",

    # Feeling happy
    ("happy", "great", "awesome", "fantastic", "wonderful", "i'm good", "good"):
        "That's wonderful to hear! Keep that positive energy going! 🎉",

    # About Python
    ("python", "programming", "code", "coding"):
        "Python is a fantastic language — clean, powerful, and beginner-friendly. You've made a great choice! 🐍",
}

EXIT_KEYWORDS = {"bye", "goodbye", "exit", "quit", "see you", "later", "cya"}


def get_response(user_input: str) -> str:
    """Return the best matching reply for user_input, or a default fallback."""
    text = user_input.lower().strip()

    for keywords, reply in RULES.items():
        if any(kw in text for kw in keywords):
            return reply

    return (
        "Hmm, I'm not sure how to answer that yet. 🤔 "
        "Try asking about: greetings, jokes, Python, or type 'help'."
    )


def is_exit(user_input: str) -> bool:
    """Return True if the user wants to quit."""
    text = user_input.lower().strip()
    return any(word in text for word in EXIT_KEYWORDS)


def chat():
    print("\n" + "="*50)
    print(f"   🤖  Welcome to {BOT_NAME}!")
    print("   Type 'bye' or 'exit' to quit.")
    print("="*50 + "\n")

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print(f"\n{BOT_NAME}: Caught an interrupt — goodbye! 👋")
            break

        if not user_input:
            print(f"{BOT_NAME}: (Please type something) 😊\n")
            continue

        response = get_response(user_input)
        print(f"{BOT_NAME}: {response}\n")

        if is_exit(user_input):
            break


if __name__ == "__main__":
    chat()
