import streamlit as st
from langchain_core.messages import HumanMessage, AIMessage

def get_response(user_input):
    # Placeholder function to simulate response from website
    return "i don't know"

# app configuration
st.set_page_config(
    page_title="Chat with Websites",
    page_icon="💬"
)
st.title("💬 Chat with Websites")
chat_history = [
    AIMessage(content="Hello! I am a bot. How can I assist you today?"),
]

# Sidebar for website URL input
with st.sidebar:
    st.header("Settings")
    websiteurl = st.text_input("Enter Website URL")


# user input area
user_query = st.chat_input("Type your message here...")
if user_query is not None and user_query!="":
    response = get_response(user_query)
    chat_history.append(HumanMessage(content=user_query))
    chat_history.append(AIMessage(content=response))
    


    