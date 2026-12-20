from intents import normalize

CRISIS_PHRASES = [
    "want to die", "wanna die", "kill myself", "end my life",
    "suicide", "suicidal", "hurt myself", "harm myself",
    "self harm", "no reason to live", "better off dead",
    "dont want to live", "do not want to live",
    "marna chahta", "marna chahti", "khud ko khatm",
    "jeena nahi chahta", "jeena nahi chahti", "zindagi khatm",
]

SAFE_PHRASES = [
    "dont want to die", "do not want to die", "not suicidal",
    "never hurt myself", "wont hurt myself",
]

CRISIS_RESPONSE = (
    "I am really glad you told me this, and I am taking it seriously. "
    "I am only a small supportive chatbot, so I cannot keep you safe on my own, "
    "but people can help you right now.\n\n"
    "Please do one of these right now:\n"
    "- Call **Tele-MANAS on 14416**. It is free, confidential and available 24x7 in India.\n"
    "- If you feel you may act on these thoughts, call **112** for emergency help.\n"
    "- Tell one person near you, a friend, family member, teacher or neighbour, "
    "and stay with them instead of being alone.\n\n"
    "You do not have to explain everything to them. Just saying "
    "\"I am not feeling safe right now, please stay with me\" is enough.\n\n"
    "I will stay here and keep talking with you. Are you alone right now?"
)

def check_crisis(text):
    cleaned = " " + normalize(text) + " "

    for phrase in SAFE_PHRASES:
        if phrase in cleaned:
            return False

    for phrase in CRISIS_PHRASES:
        if phrase in cleaned:
            return True

    return False