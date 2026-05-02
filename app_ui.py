import streamlit as st
import pandas as pd
from langchain_experimental.agents import create_csv_agent
from langchain_community.llms import Ollama

st.title("📊 Spreadsheet Chatbot")

# Store chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Upload file
uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    st.write("Preview of data:")
    st.dataframe(df)

    llm = Ollama(model="llama3")

    agent = create_csv_agent(
        llm,
        uploaded_file,
        verbose=False,
        allow_dangerous_code=True
    )

    # Display chat history
    for msg in st.session_state.messages:
        st.chat_message(msg["role"]).write(msg["content"])

    # Chat input
    user_input = st.chat_input("Ask your question...")

    if user_input:
        # Store user message
        st.session_state.messages.append({"role": "user", "content": user_input})
        st.chat_message("user").write(user_input)

        # Get response
        response = agent.run(user_input)

        # Store bot response
        st.session_state.messages.append({"role": "assistant", "content": response})
        st.chat_message("assistant").write(response)