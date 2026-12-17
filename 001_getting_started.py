from langchain_google_genai import GoogleGenerativeAI
from dotenv import load_dotenv

# Load variables from .env
load_dotenv()
 

# Initialize a Gemini model
gemini_pro = GoogleGenerativeAI(model="gemini-3.5-flash")

# Either one or both can be used with the same interface
response = gemini_pro.invoke("Tell me a joke about light bulbs!")
print(response)