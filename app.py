import streamlit as st

from chatbot import get_response

st.set_page_config(
    page_title="CalmAid",
    page_icon="🌿",
    layout="centered",
)

with st.sidebar:
    st.title("🌿 CalmAid")
    st.write(
        "A supportive chatbot that detects the emotion in your "
        "message and responds with empathy and a small coping step."
    )
    st.markdown("**How it works**")
    st.markdown(
        "- Emotion model: TF-IDF + Logistic Regression\n"
        "- 6 emotions, trained on 16,000 labelled sentences\n"
        "- Test accuracy: 88.25%\n"
        "- Intent detection for common student problems\n"
        "- Crisis safety check runs before every reply"
    )
    st.warning(
        "CalmAid is not a therapist and does not diagnose anything. "
        "If you feel unsafe, please contact local emergency services "
        "or a trusted person near you."
    )
    if st.button("Clear chat"):
        st.session_state.messages = []
        st.session_state.turn = 0
        st.rerun()

st.title("🌿 CalmAid")
st.caption("Tell me how you are feeling. I will listen first, then suggest one small step.")

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hello, I am CalmAid. How are you feeling today, honestly?",
        }
    ]
    st.session_state.turn = 0

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if message.get("meta"):
            st.caption(message["meta"])

user_text = st.chat_input("Write what is on your mind...")

if user_text:
    st.session_state.messages.append(
        {"role": "user", "content": user_text}
    )
    with st.chat_message("user"):
        st.markdown(user_text)

    result = get_response(user_text, turn=st.session_state.turn)
    st.session_state.turn += 1

    if result["crisis"]:
        meta = "Safety check: crisis support shown"
    else:
        meta = (
            f"Detected emotion: {result['emotion']} "
            f"({result['confidence']:.0%} confidence) · "
            f"Topic: {result['intent'].replace('_', ' ')}"
        )

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": result["reply"],
            "meta": meta,
        }
    )
    with st.chat_message("assistant"):
        st.markdown(result["reply"])
        st.caption(meta)