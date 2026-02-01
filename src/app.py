import streamlit as st
from langchain_core.messages import HumanMessage, AIMessage
from langchain_community.document_loaders import WebBaseLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

# 🔧 NEW (LCEL)
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

from dotenv import load_dotenv
load_dotenv()


def get_response(user_query):
    retriever = get_context_retriever(st.session_state.vector_store)
    rag_chain = get_conversational_rag_chain(retriever)

    response = rag_chain.invoke({
        "question": user_query,
        "chat_history": st.session_state.chat_history
    })

    return response



def get_context_retriever(vector_store):
    retriever = vector_store.as_retriever(search_kwargs={"k": 4})
    return retriever


def get_conversational_rag_chain(retriever):
    llm = ChatGoogleGenerativeAI(
        model="gemini-pro",
        temperature=0.7,
        convert_system_message_to_human=True
    )


    prompt = ChatPromptTemplate.from_messages([
        ("system", "Answer the question using ONLY the context below:\n\n{context}"),
        MessagesPlaceholder(variable_name="chat_history"),
        ("human", "{question}")
    ])

    rag_chain = (
        {
            "context": lambda x: retriever.invoke(x["question"]),  # 🔧 FIX
            "question": lambda x: x["question"],                  # 🔧 FIX
            "chat_history": lambda x: x["chat_history"]
        }
        | prompt
        | llm
        | StrOutputParser()
    )

    return rag_chain




@st.cache_resource
def get_vectorstore_from_website(url):
    loader = WebBaseLoader(url)
    docs = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )
    chunks = splitter.split_documents(docs)

    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )
    )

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

if websiteurl is None or websiteurl == "":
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
if user_query is not None and user_query != "":
    response = get_response(user_query)
    st.session_state.chat_history.append(HumanMessage(content=user_query))
    st.session_state.chat_history.append(AIMessage(content=response))

# conversation
for message in st.session_state.chat_history:
    if isinstance(message, AIMessage):
        with st.chat_message("AI"):
            st.write(message.content)
    elif isinstance(message, HumanMessage):
        with st.chat_message("Human"):
            st.write(message.content)