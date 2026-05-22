import streamlit as st
from openai import OpenAI

# Page setup aur title
st.set_page_config(page_title="Mera Mobile AI", page_icon="📱")
st.title("📱 Mera Apna AI Chatbot")
st.write("Yeh chatbot maine poora mobile se banaya hai!")

# Sidebar mein API Key aur instructions
with st.sidebar:
    st.header("⚙️ Settings")
    api_key = st.text_input("Apni OpenRouter API Key dalein:", type="password")
    st.markdown("[OpenRouter.ai](https://openrouter.ai/) par jaakar free account banayein aur ek free key generate karke yahan dalein.")

# Chat history initialize karna
if "messages" not in st.session_state:
    st.session_state.messages = []

# Purani baatein screen par dikhane ke liye
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input box
if prompt := st.chat_input("Yahan kuch bhi type karein..."):
    # User ka message screen par dikhayein
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # AI Response process
    if not api_key:
        st.warning("Kripya pehle Sidebar mein apni OpenRouter API Key dalein!")
    else:
        try:
            # OpenRouter client configuration
            client = OpenAI(
                base_url="https://openrouter.ai/api/v1",
                api_key=api_key,
            )
            
            with st.chat_message("assistant"):
                message_placeholder = st.empty()
                
                # Naya Updated Free Model Jo Bilkul Chalega
                response = client.chat.completions.create(
                    model="google/gemini-2.5-flash:free", 
                    messages=[
                        {"role": m["role"], "content": m["content"]} 
                        for m in st.session_state.messages
                    ]
                )
                
                full_response = response.choices[0].message.content
                message_placeholder.markdown(full_response)
                
            st.session_state.messages.append({"role": "assistant", "content": full_response})
            
        except Exception as e:
            st.error(f"Kuch galti hui: {e}\nKripya check karein ki aapki API key sahi hai ya nahi.")
