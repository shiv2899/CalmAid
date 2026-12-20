import joblib
from functools import lru_cache

from intents import detect_intent
from safety import check_crisis, CRISIS_RESPONSE
from responses import EMPATHY, COPING, FOLLOW_UP

PROBLEM_INTENTS = {
    "exam_stress", "sleep_problem", "loneliness", "relationship",
    "family_pressure", "self_doubt", "anxiety", "anger", "low_motivation",
}

@lru_cache(maxsize=1)
def load_model():
    return joblib.load("calmaid_emotion_model.pkl")

def predict_emotion(text):
    model = load_model()
    probabilities = model.predict_proba([text])[0]
    best_index = probabilities.argmax()
    emotion = model.classes_[best_index]
    confidence = float(probabilities[best_index])
    return emotion, confidence

def pick(options, turn):
    return options[turn % len(options)]

def get_response(text, turn=0):
    text = str(text).strip()

    if not text:
        return {
            "reply": "I am here. You can write whatever is on your mind, even in a few words.",
            "emotion": "neutral",
            "confidence": 0.0,
            "intent": "general",
            "crisis": False,
        }

    if check_crisis(text):
        return {
            "reply": CRISIS_RESPONSE,
            "emotion": "crisis",
            "confidence": 1.0,
            "intent": "crisis",
            "crisis": True,
        }

    intent, score, matched = detect_intent(text)
    emotion, confidence = predict_emotion(text)

    negative_turn = any(word in text.lower() for word in (
        " but ", " however ", " still ", " though ",
    ))

    if (
        emotion in ("joy", "love")
        and confidence >= 0.60
        and not negative_turn
        and intent not in ("gratitude", "greeting")
    ):
        return {
            "reply": (
                "That is really good to hear. "
                "Moments like this are worth noticing, especially on hard days. "
                "What went well for you?"
            ),
            "emotion": emotion,
            "confidence": round(confidence, 3),
            "intent": "positive",
            "crisis": False,
        }

    empathy_emotion = emotion

    if confidence < 0.45:
        empathy_emotion = "neutral"

    if emotion in ("joy", "love") and intent in PROBLEM_INTENTS:
        empathy_emotion = "neutral"

    empathy = pick(EMPATHY.get(empathy_emotion, EMPATHY["neutral"]), turn)
    coping = pick(COPING.get(intent, COPING["general"]), turn)
    follow_up = FOLLOW_UP.get(intent, FOLLOW_UP["general"])

    if intent in ("greeting", "gratitude"):
        reply = f"{coping} {follow_up}"
    else:
        reply = f"{empathy} {coping} {follow_up}"

    return {
        "reply": reply,
        "emotion": emotion,
        "confidence": round(confidence, 3),
        "intent": intent,
        "crisis": False,
    }