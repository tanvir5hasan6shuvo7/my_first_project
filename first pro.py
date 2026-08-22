from dotenv import load_dotenv
from google import genai
import os

# .env load
load_dotenv()

# Client create
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# Chat create
chat = client.chats.create(
    model="gemini-3.6-flash"
)

print("🤖 Gemini Chatbot")
print("Type 'exit' to quit\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Goodbye! 👋")
        break

    try:
        response = chat.send_message(user_input)
        print(f"\nGemini: {response.text}\n")

    except Exception as e:
        print(f"Error: {e}")