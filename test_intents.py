from intents import detect_intent

sentences = [
    "I am feeling very stressed because of my exams",
    "I cannot sleep at night and my mind keeps running",
    "I feel so lonely, nobody talks to me",
    "My girlfriend broke up with me last week",
    "My parents keep comparing me with my cousin",
    "I am useless, everyone is better than me",
    "I keep overthinking about my future",
    "I am so angry and frustrated today",
    "I have no motivation to study",
    "Thank you, I feel much better now",
    "Hello",
    "I am happy, my exam went very well",
    "I love to sleep early",
    "Hi, I cannot sleep since two days",
    "ok",
]

for s in sentences:
    intent, score, matched = detect_intent(s)
    print(f"{intent:18} score={score}  matched={matched}")
    print(f"   {s}")