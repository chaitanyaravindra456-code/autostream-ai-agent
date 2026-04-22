import streamlit as st
from agent.graph import process_message
from agent.tools import mock_lead_capture

st.title("🚀 AutoStream AI Sales Agent")

# Initialize state
if "state" not in st.session_state:
    st.session_state.state = {"score": 0, "persona": "general"}

if "chat" not in st.session_state:
    st.session_state.chat = []

if "capture_mode" not in st.session_state:
    st.session_state.capture_mode = False

# Input
user = st.text_input("You:")

if user:
    response, strategy = process_message(st.session_state.state, user)

    st.session_state.chat.append(("You", user))
    st.session_state.chat.append(("Bot", response))

    # Show score
    st.progress(st.session_state.state["score"] / 100)
    st.success(f"Score: {st.session_state.state['score']} | Strategy: {strategy}")

    # 🔥 FIX: detect capture from response also
    if strategy == "capture_lead" or "enter your details" in response.lower():
        st.session_state.capture_mode = True

# Show chat
for sender, msg in st.session_state.chat:
    st.write(f"**{sender}:** {msg}")

# 🔥 FORM (always controlled here)
if st.session_state.capture_mode:
    st.subheader("Enter Details")

    name = st.text_input("Name")
    email = st.text_input("Email")
    platform = st.selectbox("Platform", ["YouTube", "Instagram"])

    if st.button("Submit"):
        if "@" not in email:
            st.error("Invalid email")
        else:
            mock_lead_capture(name, email, platform)
            st.success("Lead captured successfully!")
            st.session_state.capture_mode = False