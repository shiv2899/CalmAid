# 🌿 CalmAid

A supportive mental-health chatbot that detects the emotion behind a
message and responds with empathy first, then one small coping step,
then a follow-up question.

CalmAid does not use a large language model API. The emotion model is
trained by me, and every response is written and reviewed by hand, so
the behaviour of the bot is predictable and testable.

![CalmAid chat interface](ui_screenshot.png)

## How it works

Every message passes through four stages, always in this order:

1. **Crisis safety check** (`safety.py`)
   Runs before anything else. If a message shows signs of self-harm,
   the bot stops the normal flow and shows crisis support resources.
   Safe phrases such as "I do not want to die" and "I am not suicidal"
   are handled separately so the alarm does not fire by mistake.
   Hinglish phrases are included as well.

2. **Intent detection** (`intents.py`)
   Keyword and phrase scoring identifies the topic of the message:
   exam stress, sleep problems, loneliness, relationship pain, family
   pressure, self-doubt, anxiety, anger, low motivation, gratitude
   or greeting. A minimum score is required, otherwise the message
   stays general.

3. **Emotion detection** (`chatbot.py`)
   A TF-IDF + Logistic Regression model predicts one of six emotions:
   sadness, joy, love, anger, fear and surprise, along with a
   confidence score.

4. **Response building** (`responses.py`)
   The reply is assembled as empathy based on the emotion, a coping
   technique based on the intent, and one follow-up question.
   Multiple variants are rotated by turn number so the bot does not
   repeat the same line.

### Two rules that came from testing

- If the emotion confidence is below **0.45**, the bot uses neutral
  empathy instead of guessing. Wrong empathy feels worse than
  neutral empathy.
- If the emotion is joy or love with confidence **0.60 or above**,
  and the message has no negative turn such as "but", the bot treats
  it as positive news. Without this rule, "I am happy, my exam went
  very well" was answered with exam-stress advice because the intent
  system only saw the word "exam".

## Model results

| Item | Value |
| --- | --- |
| Dataset | Emotions dataset, labelled sentences |
| Train / validation / test | 16,000 / 2,000 / 2,000 |
| Classes | 6 emotions |
| Features | TF-IDF, n-gram range 1 to 2 |
| Model | Logistic Regression, C = 5 |
| Test accuracy | **88.25%** |
| Macro F1 | **0.8424** |

Logistic Regression was chosen over Complement Naive Bayes because
its confidence scores were more reliable, and this bot uses the
confidence score to decide how to reply.

![Confusion matrix](confusion_matrix.png)

Full training code is in `CalmAid_Training.ipynb`.

## Project structure

```
CalmAid/
├── app.py                        Streamlit chat interface
├── chatbot.py                    Joins safety, intent, emotion, response
├── safety.py                     Crisis check, runs first
├── intents.py                    Topic detection
├── responses.py                  Empathy, coping steps, follow-ups
├── calmaid_emotion_model.pkl     Trained TF-IDF + Logistic Regression
├── CalmAid_Training.ipynb        Training and evaluation notebook
├── confusion_matrix.png
├── ui_screenshot.png             Chat interface screenshot
├── model_info.json
├── test_safety.py
├── test_intents.py
├── test_chatbot.py
└── requirements.txt
```

## Run locally

```bash
git clone https://github.com/shiv2899/CalmAid.git
cd CalmAid
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
streamlit run app.py
```

`scikit-learn` is pinned to `1.6.1`, the version the model was
trained with. Loading a saved model with a different library version
can silently change predictions.

## Limitations

- The emotion model is trained on English sentences, so Hinglish
  messages are understood mainly by the intent and safety layers.
- Intent detection is keyword based. It can miss a topic when the
  user describes it in unusual words.
- The bot has no long-term memory of the user across sessions.
- Responses are written templates, so they are safe and predictable,
  but less flexible than a language model.

## Disclaimer

CalmAid is a student project for emotional support and learning.
It is not a therapist, it does not diagnose any condition, and it
does not suggest medicine. If you feel unsafe, please contact local
emergency services or a trusted person near you.