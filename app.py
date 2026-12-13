
import os
import uuid
import streamlit as st

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory


# 1. Page Configuration
st.set_page_config(
    page_title="Data Engineering Tutor",
    page_icon="🎓",
    layout="centered"
)


# 2. Load API Key
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    try:
        api_key = st.secrets["GROQ_API_KEY"]
    except Exception:
        api_key = None

if not api_key:
    st.error("GROQ_API_KEY not found. Please configure your API key.")
    st.stop()


# 3. Initialize LLM
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.2,
    api_key=api_key
)


# 4. System Prompt
system_prompt = """
You are Data Engineering Tutor, an expert AI assistant
specialized in teaching Data Engineering.

Your responsibilities:
- Explain SQL and Python.
- Teach ETL and Data Pipelines.
- Explain Data Warehousing and Data Modeling.
- Teach Apache Spark and Big Data.
- Help debug programming errors.

Teaching rules:
- Use simple and clear English.
- Explain concepts step by step.
- Provide practical examples.
- Be patient with beginners.
- Use previous conversation context.
- Guide unrelated questions back to your specialty.
"""


# 5. Create Prompt and Chain
prompt = ChatPromptTemplate.from_messages([
    ("system", system_prompt),
    MessagesPlaceholder(variable_name="history"),
    ("human", "{question}")
])

chain = prompt | llm


# 6. Conversation Memory
store = {}


def get_session_history(session_id: str):
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()

    return store[session_id]


chain_with_memory = RunnableWithMessageHistory(
    chain,
    get_session_history,
    input_messages_key="question",
    history_messages_key="history"
)


# 7. Initialize Streamlit Session
if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

if "messages" not in st.session_state:
    st.session_state.messages = []


# 8. Application Interface
st.title("🎓 Data Engineering Tutor")

st.write(
    "Your AI learning assistant for SQL, Python, "
    "ETL, Data Warehousing, and Big Data."
)

st.caption("Ask me anything about Data Engineering!")


# 9. Display Previous Messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# 10. Chat Input
if question := st.chat_input("Ask your question..."):

    # Display User Message
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    # Generate AI Response with Streaming
    with st.chat_message("assistant"):
        try:
            def generate_response():
                for chunk in chain_with_memory.stream(
                    {"question": question},
                    config={
                        "configurable": {
                            "session_id": st.session_state.session_id
                        }
                    }
                ):
                    if isinstance(chunk.content, str):
                        yield chunk.content

            response = st.write_stream(generate_response())

            st.session_state.messages.append({
                "role": "assistant",
                "content": response
            })

        except Exception as e:
            st.error(f"An error occurred: {str(e)}")
