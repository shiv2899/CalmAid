from chatbot import get_response

messages = [
    "Hello",
    "I cannot sleep at night and my mind keeps running",
    "I am very stressed about my exams, syllabus is not finished",
    "My parents keep comparing me with my cousin",
    "I feel so lonely, nobody talks to me",
    "I am happy, my exam went very well",
    "Thank you, I feel much better now",
    "I feel like I want to die",
]

for turn, message in enumerate(messages):
    result = get_response(message, turn=turn)
    print("=" * 60)
    print("USER   :", message)
    print("EMOTION:", result["emotion"], "| CONFIDENCE:", result["confidence"])
    print("INTENT :", result["intent"], "| CRISIS:", result["crisis"])
    print("CALMAID:", result["reply"])