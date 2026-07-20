import os
from pathlib import Path

from dotenv import load_dotenv
from groq import Groq

load_dotenv()

MY_API_KEY = os.getenv("GROQ_API_KEY")

if not MY_API_KEY: raise ValueError("GROQ API KEY MISSING")

client = Groq(api_key=MY_API_KEY)

model="llama-3.3-70b-versatile"
role="user"
prompt="Explain Next.js App Router with a simple example."


message ={
    'role':role,
    'content':prompt
}

messages = [message]


response = client.chat.completions.create(model=model, messages=messages)
# print(response)

print(response.choices[0].message.content)