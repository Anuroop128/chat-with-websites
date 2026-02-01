import streamlit as st
from langchain_core.messages import HumanMessage, AIMessage
from langchain_community.document_loaders import WebBaseLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate , MessagesPlaceholder
from langchain.chains import (
    create_history_aware_retriever , create_retrieval_chain
)
from langchain.chains.combine_documents import create_stuff_documents_chain



# from langchain_community.embeddings import HuggingFaceEmbeddings
# embedding = HuggingFaceEmbeddings(
#     model_name="all-MiniLM-L6-v2"
# )

from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env file


def get_response(user_query):
    """Placeholder function to simulate response from website"""
    # create conversation chain
    retriever_chain = get_context_retriever_chain(st.session_state.vector_store)
    conversation_rag_chain = get_context_retriever_chain(retriever_chain)

    response = conversation_rag_chain.invoke({
        "chat_history": st.session_state.chat_history,
        "input": user_query

    })
    return response["answer"]

def get_context_retriever_chain(vector_store):
    llm = ChatOpenAI(model="gpt-4o-mini")
    retriever = vector_store.as_retriever()

    prompt = ChatPromptTemplate.from_messages([
        MessagesPlaceholder(variable_name="chat_history"),
        ("user","{input}"),
        ("user","Given the above conversation, generate a search query to look up in order to get information relevant to the conversation")
    ])

    retriever_chain = create_history_aware_retriever(
        llm=llm,
        retriever=retriever,
        prompt=prompt
    )
    return retriever_chain
        

def get_context_retriever_chain(retriever_chain):
    llm = ChatOpenAI(model="gpt-4o-mini")
    prompt = ChatPromptTemplate.from_messages([
        ("system","Answer the user's questions based on the below context:\n\n{context}"),
        MessagesPlaceholder(variable_name="chat_history"),
        ("user","{input}"),
    ])

    stuff_docs_chain = create_stuff_documents_chain(llm,prompt)
    return create_retrieval_chain(retriever_chain,stuff_docs_chain)


@st.cache_resource
def get_vectorstore_from_website(url):
    # get the texts from the website
    loader = WebBaseLoader(url)
    doc = loader.load()

    text_splitter = RecursiveCharacterTextSplitter()
    doc_chunks = text_splitter.split_documents(doc) # split into chunks

    # create vectorstore form the chunks
    vector_store = Chroma.from_documents(
        documents=doc_chunks,
        embedding=OpenAIEmbeddings(model="text-embedding-3-small")
    )

    # vector_store = Chroma.from_documents(documents=doc_chunks,embedding=embedding)
    return vector_store

# app configuration
st.set_page_config(
    page_title="Chat with Websites",
    page_icon="💬"
)
st.title("💬 Chat with Websites")



# Sidebar for website URL input
with st.sidebar:
    st.header("Settings")
    websiteurl = st.text_input("Enter Website URL")

if websiteurl is None or websiteurl=="":
    st.warning("Please enter a valid website URL in the sidebar to start chatting.")
    st.stop()



# session state
if "chat_history" not in st.session_state:
    st.session_state.chat_history = [
        AIMessage(content="Hello! I am a bot. How can I assist you today?"),
    ]
if "vector_store" not in st.session_state:
    st.session_state.vector_store = get_vectorstore_from_website(websiteurl)





# user input area
user_query = st.chat_input("Type your message here...")
if user_query is not None and user_query!="":
    response = get_response(user_query)
    st.write(response)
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