import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv(dotenv_path=".env")

api_key = os.getenv("GROQ_API_KEY")
print("DEBUG KEY:", api_key)   

client = Groq(api_key=api_key)

def get_groq_client():
    return client