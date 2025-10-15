from dotenv import load_dotenv
import os
import json
import requests

load_dotenv()

apikey = os.getenv("OPENAI_API_KEY")

def call_openai_api(api_key, prompt):
    url = "https://api.openai.com/v1/chat/completions"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}"
    }
    data = {
        "model": "gpt-4o-mini",
        "messages": [{"role": "user", "content": prompt}]
    }
    
    response = requests.post(url, headers=headers, json=data)
    return response.json()
    #try:
    #    response_data = response.json()
    #except requests.exceptions.RequestException as e:
    #    print(f"Error calling OpenAI API: {e}")

api_response = call_openai_api(apikey, "Escribe un breve poema sobre la naturaleza.")

print(json.dumps(api_response, indent=2))
print(api_response['choices'][0]['message']['content'])