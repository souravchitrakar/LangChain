
from langchain_google_genai import GoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage

from dotenv import load_dotenv

# Load variables from .env
load_dotenv()

# Initialize a Gemini model
chat = GoogleGenerativeAI(model="gemini-3.5-flash")

messages = [
    SystemMessage(content="You're a helpful programming assistant"),
    HumanMessage(content="Write a Python function to calculate factorial")
]

response = chat.invoke(messages)

print(response)