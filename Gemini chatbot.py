import requests
import os 
from dotenv import load_dotenv
load_dotenv()
api_key= os.getenv("GEMINI_API_KEY")

def request_to_ai(message):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={api_key}"
    response = requests.post(url, json=message)
    
    data=response.json()
    if response.status_code==200:
        return data["candidates"][0]["content"]["parts"][0]["text"]
    else:
        print("Error",data)

chat_history=[]
while True:
    input_data=input("You: ")
    chat_history.append({
        "role":"user",
        "parts":[{"text":input_data}]
    })
    print(chat_history)
    if input_data.lower()=="exit":
        print("Come when needed Bye!!!.")
        break
    message = {
    "contents":chat_history
    }
    ai_responce=request_to_ai(message)
    print("AI:",ai_responce)
    chat_history.append(
        {
            "role":"model",
            "parts":[
                {
                   "text": ai_responce
                }
            ]
        }
    )
  



