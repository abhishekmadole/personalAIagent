import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client=genai.Client(api_key=api_key)

# response = client.models.generate_content(
#     model="gemini-3.5-flash-lite",
#     contents="Explain what an AI agent is in simple words."
# )

# print(response.text)

while True:
    querry=input("you: ").strip()

    if querry.lower() =="exit":
        print("Agent: Bye Cutie")
        break

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=querry
    )

    print("Agent: ",response.text)