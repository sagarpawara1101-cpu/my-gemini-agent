from google import genai
import streamlit as st

# 1. Page Title and Layout
st.set_page_config(page_title="My Gemini Clone", page_icon="✨", layout="centered")
st.title("✨ My Gemini AI Assistant")
st.write("Welcome! This is your custom AI agent.")

# 2. Add your Gemini API Key here
API_KEY = "AQ.Ab8RN6I-osWzLiyXCCJRVqrZVgkE77E6ZcVJGts13bSZkIEwxg"

# 3. Initialize Chat History Memory
if "messages" not in st.session_state:
    st.session_state.messages = []

# 4. Show past messages on the screen
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 5. Handle Chat Box Inputs
if user_input := st.chat_input("Type your message here..."):
    with st.chat_message("user"):
        st.markdown(user_input)
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("assistant"):
        try:
            # Connect to the real Gemini model brain using your key
            client = genai.Client(api_key=API_KEY)
            
            # Request a live response from the model
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=user_input,
            )
            reply = response.text
            
        except Exception as e:
            # If anything goes wrong with the key or connection, show the error
            reply = f"Error connecting to Gemini: {e}"

        # Print the real AI response on your application screen
        st.markdown(reply)
        st.session_state.messages.append({"role": "assistant", "content": reply})