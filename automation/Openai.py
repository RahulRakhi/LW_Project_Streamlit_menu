def Automation_genai():


    import google.generativeai as genai
    import streamlit as st
    
    # Configure your Google API key
    API_KEY = "xxxxxxxxxxxxx"
    genai.configure(api_key=API_KEY)
    
    # Initialize the Gemini model
    model = genai.GenerativeModel("gemini-2.5-flash")
    
    # Streamlit app
    st.title("🤖 ChatGPT Automation Agent - Career Counselor")
    
    # Chat history stored in session state
    if "history" not in st.session_state:
        st.session_state.history = [
            {
                "role": "user",
                "parts": ["You are a career counselor who helps users choose and understand career options."]
            }
        ]
    
    # User input
    user_input = st.text_input("Ask me anything about careers in AI or related fields:")
    
    if user_input:
        # Append user message to history
        st.session_state.history.append({"role": "user", "parts": [user_input]})
    
        # Start chat with history
        chat = model.start_chat(history=st.session_state.history)
    
        # Send user message and get response
        response = chat.send_message(user_input)
    
        # Append assistant reply to history
        st.session_state.history.append({"role": "assistant", "parts": [response.text]})
    
        # Display assistant response
        st.write(f"**Agent:** {response.text}")
    
    # Show full chat history (optional)
    if st.checkbox("Show full conversation history"):
        for msg in st.session_state.history:
            role = msg["role"].capitalize()
            text = " ".join(msg["parts"])
            st.markdown(f"**{role}:** {text}")

Automation_genai() 