
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv

load_dotenv()

# Create a template
template = ChatPromptTemplate.from_messages([
    ("system", "You are an experienced programmer and mathematical analyst."),
    ("human", "{problem}")
])

# Initialize Gemini with extended thinking
chat = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash",
    thinking_level="high",
    include_thoughts=True,
    max_output_tokens=8192
)

# Create a chain
chain = template | chat

# Complex algorithmic problem
problem = """
Design an algorithm to find the kth largest element in an unsorted array
with the optimal time complexity.

Analyze the time and space complexity of your solution
and explain why it's optimal.
"""

# Invoke the chain
response = chain.invoke({"problem": problem})

print(response.content)
