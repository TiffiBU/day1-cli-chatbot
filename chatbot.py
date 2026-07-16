from openai import OpenAI
from dotenv import load_dotenv
import os

# Load your API key from the .env file
load_dotenv()

# Connect to OpenAI
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# This stores the conversation history
history = []

print("🤖 AI Chatbot ready! Type 'quit' to exit.\n")

# Keep the chat running until the user types 'quit'
while True:
    user_input = input("You: ")
    
    if user_input.lower() == "quit":
        print("Goodbye!")
        break
    
    # Add the user's message to history
    history.append({"role": "user", "content": user_input})
    
    # Send the conversation to OpenAI
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=history
    )
    
    # Get the reply
    reply = response.choices[0].message.content
    
    # Add the reply to history so it remembers the conversation
    history.append({"role": "assistant", "content": reply})
    
    print(f"\nAI: {reply}\n")
    