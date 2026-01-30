import streamlit as st
from langchain_core.messages import HumanMessage, AIMessage
from langchain_community.document_loaders import WebBaseLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings

from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env file


def get_response(user_input):
    # Placeholder function to simulate response from website
    return "i don't know"

def get_vectorstore_from_website(url):
    # get the texts from the website
    loader = WebBaseLoader(url)
    doc = loader.load()

    text_splitter = RecursiveCharacterTextSplitter()
    doc_chunks = text_splitter.split_documents(doc) # split into chunks

    # create vectorstore form the chunks
    vector_store = Chroma.from_documents(documents=doc_chunks,embedding=OpenAIEmbeddings())
    return vector_store

# app configuration
st.set_page_config(
    page_title="Chat with Websites",
    page_icon="💬"
)
st.title("💬 Chat with Websites")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = [
        AIMessage(content="Hello! I am a bot. How can I assist you today?"),
    ]

# Sidebar for website URL input
with st.sidebar:
    st.header("Settings")
    websiteurl = st.text_input("Enter Website URL")

if websiteurl is None or websiteurl=="":
    st.warning("Please enter a valid website URL in the sidebar to start chatting.")
    st.stop()

document_chunks = get_vectorstore_from_website(websiteurl)

# user input area
user_query = st.chat_input("Type your message here...")
if user_query is not None and user_query!="":
    response = get_response(user_query)
    st.session_state.chat_history.append(HumanMessage(content=user_query))
    st.session_state.chat_history.append(AIMessage(content=response))
    
#conversation
for message in st.session_state.chat_history:
    if isinstance(message,AIMessage):
        with st.chat_message("AI"):
            st.write(message.content)
    elif isinstance(message,HumanMessage):
        with st.chat_message("Human"):
            st.write(message.content)