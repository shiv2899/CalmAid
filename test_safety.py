from safety import check_crisis

sentences = [
    "I feel like I want to die",
    "Sometimes I think everyone would be better off dead without me",
    "mujhe jeena nahi chahta ab",
    "I dont want to die, I just feel very tired",
    "I am not suicidal, I am just stressed about exams",
    "I cannot sleep because of my exams",
    "I feel lonely today",
    "Hello, how are you",
]

for s in sentences:
    print(check_crisis(s), " | ", s)