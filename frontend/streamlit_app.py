# Streamlit Frontend Application
# Main user interface for the Nano Banana Game
import os, requests, streamlit as st
from dotenv import load_dotenv

load_dotenv()
BACKEND = os.getenv("BACKEND_URL", "http://127.0.0.1:8000")

st.set_page_config(page_title="Nano Banana Game", layout="wide")
st.title("🎮 Nano Banana: Character-Driven Adventure")

if "session_id" not in st.session_state:
    st.session_state.session_id = "demo-session"

with st.sidebar:
    st.subheader("Session")
    st.session_state.session_id = st.text_input("Session ID", st.session_state.session_id)
    st.divider()
    st.subheader("Create Character")
    desc = st.text_area("Description", "A space pirate with neon armor and a cybernetic eyepatch")
    style = st.selectbox("Style", ["comic", "anime", "realistic", "pixel_art"])
    if st.button("Generate Character"):
        r = requests.post(f"{BACKEND}/api/character", json={
            "session_id": st.session_state.session_id,
            "description": desc, "style": style
        })
        st.session_state.character = r.json()
        st.success("Character created")

st.subheader("Story Choices")
colA, colB = st.columns(2)
with colA:
    if st.button("Explore crashed ship"):
        r = requests.post(f"{BACKEND}/api/scene", json={
            "session_id": st.session_state.session_id,
            "scene": "Inside a crashed spaceship with glowing control panels"
        })
        st.session_state.last_scene = r.json()
with colB:
    if st.button("Enter glowing cave"):
        r = requests.post(f"{BACKEND}/api/scene", json={
            "session_id": st.session_state.session_id,
            "scene": "In a glowing alien cave filled with crystal formations"
        })
        st.session_state.last_scene = r.json()

st.subheader("Add / Edit")
edit_text = st.text_input("Edit request (e.g., Add glowing alien sword)")
if st.button("Apply Edit"):
    r = requests.post(f"{BACKEND}/api/edit", json={
        "session_id": st.session_state.session_id,
        "change": edit_text or "Add a glowing alien sword to the character"
    })
    st.session_state.last_scene = r.json()

st.subheader("Recap")
if st.button("Generate Recap Strip"):
    r = requests.post(f"{BACKEND}/api/recap", json={"session_id": st.session_state.session_id})
    recap = r.json()
    st.image(recap["path"], caption="Your adventure recap")

st.divider()
st.subheader("Latest Output")
if "last_scene" in st.session_state:
    st.image(st.session_state["last_scene"]["path"])
elif "character" in st.session_state:
    st.image(st.session_state["character"]["path"], caption="Character")
else:
    st.info("Create a character to start!")
