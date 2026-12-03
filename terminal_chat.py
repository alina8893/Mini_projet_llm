import os
import time
from dotenv import load_dotenv
from groq import Groq, APIStatusError, APIConnectionError

load_dotenv()  # lit la clé dans .env

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

