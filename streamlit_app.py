"""Streamlit interface for the same vetted notes as the local server."""
import urllib.error
import streamlit as st
import app

st.set_page_config(page_title="Samvidhana", page_icon="📖")
st.title("Samvidhana · ಸಂವಿಧಾನ")
st.caption("Indian Constitution · NCERT Classes 6–12 · 37 study notes")
lang = st.sidebar.selectbox("Answer language", ["auto","kn","en"],
    format_func={"auto":"Auto","kn":"ಕನ್ನಡ","en":"English"}.get)
st.sidebar.caption("Groq configured" if app.KEY else "Local search")
if st.sidebar.button("New chat"):
    st.session_state.history = []
history = st.session_state.setdefault("history", [])
if not history:
    st.write("Try “What is Article 21?” or “ಶಿಕ್ಷಣದ ಹಕ್ಕು ಯಾವ ಅನುಚ್ಛೇದ?”")

def render(question, note):
    with st.chat_message("user"):
        st.text(question)
    if note:
        with st.chat_message("assistant"):
            st.subheader(note["ref"])
            st.write(note["text"])
            for grade,title,url in note["sources"]:
                st.markdown(f"[NCERT · Class {grade} · {title}]({url})")

for question, note in history:
    render(question, note)
if question := st.chat_input("Ask about the Constitution · ನಿಮ್ಮ ಪ್ರಶ್ನೆ ಕೇಳಿ", max_chars=350):
    try:
        note = app.answer(question, lang)
    except urllib.error.HTTPError as exc:
        st.error(f"Groq returned HTTP {exc.code}. Check the configured model, key and quota.")
    except (OSError, ValueError, KeyError, TypeError, IndexError):
        st.error("Could not read a response from Groq. Please try again.")
    else:
        history.append((question, note))
        render(question, note)
        if not note:
            st.caption("ಹೊಂದುವ ಪಾಠ ಸಿಗಲಿಲ್ಲ · No matching note")
