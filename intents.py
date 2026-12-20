import re

INTENT_KEYWORDS = {
    "exam_stress": {
        "exam": 3, "exams": 3, "test tomorrow": 3, "paper": 2,
        "syllabus": 3, "marks": 2, "result": 2, "fail": 2,
        "failed": 2, "study": 1, "studying": 1, "assignment": 2,
        "placement": 2, "interview": 2, "backlog": 3,
    },
    "sleep_problem": {
        "cannot sleep": 4, "cant sleep": 4, "no sleep": 4,
        "sleep": 2, "insomnia": 4, "awake all night": 4,
        "wake up at night": 3, "nightmares": 3, "tired all day": 2,
    },
    "loneliness": {
        "lonely": 4, "alone": 3, "no friends": 4, "nobody talks": 4,
        "no one cares": 4, "left out": 3, "isolated": 4,
        "miss my friends": 2, "no one to talk": 4,
    },
    "relationship": {
        "breakup": 4, "broke up": 4, "girlfriend": 3, "boyfriend": 3,
        "she left": 3, "he left": 3, "heartbroken": 4,
        "miss her": 3, "miss him": 3, "fight with my friend": 3,
    },
    "family_pressure": {
        "parents": 3, "father": 2, "mother": 2, "family": 2,
        "ghar": 2, "pressure from home": 4, "they compare": 3,
        "relatives": 3, "expectations": 2, "comparing me": 3, "compare me": 3,
    },
    "self_doubt": {
        "i am useless": 4, "good for nothing": 4, "i am a failure": 4,
        "not good enough": 4, "everyone is better": 3,
        "compare myself": 3, "no confidence": 3, "i cant do anything": 4,
    },
    "anxiety": {
        "anxious": 4, "anxiety": 4, "panic": 4, "overthinking": 4,
        "mind keeps running": 4, "restless": 3, "worried": 2,
        "scared about my future": 3, "nervous": 2,
    },
    "anger": {
        "angry": 3, "anger": 3, "frustrated": 3, "irritated": 3,
        "so mad": 3, "annoyed": 2, "losing my temper": 4,
    },
    "low_motivation": {
        "no motivation": 4, "dont feel like doing": 4, "lazy": 2,
        "procrastinating": 3, "gave up": 3, "no energy": 3,
        "feel like doing nothing": 4,
    },
    "gratitude": {
        "thank you": 3, "thanks": 3, "feel better": 3,
        "feeling better": 3, "that helped": 3, "much better now": 3,
    },
    "greeting": {
        "hello": 2, "hi": 1, "hey": 1, "good morning": 2,
        "good evening": 2, "namaste": 2,
    },
}

def normalize(text):
    text = str(text).lower()
    text = text.replace("can't", "cant").replace("cannot", "cannot")
    text = text.replace("don't", "dont").replace("doesn't", "doesnt")
    text = re.sub(r"[^a-z\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text

def detect_intent(text):
    cleaned = " " + normalize(text) + " "
    scores = {}
    matched = {}

    for intent, keywords in INTENT_KEYWORDS.items():
        total = 0
        hits = []
        for phrase, weight in keywords.items():
            if " " + phrase + " " in cleaned or phrase in cleaned:
                total += weight
                hits.append(phrase)
        if total > 0:
            scores[intent] = total
            matched[intent] = hits

    if not scores:
        return "general", 0, []

    best = max(scores, key=scores.get)

    if scores[best] < 3 and best not in ("greeting", "gratitude"):
        return "general", scores[best], matched[best]

    return best, scores[best], matched[best]