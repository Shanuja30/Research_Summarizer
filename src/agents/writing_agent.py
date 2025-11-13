from utils.env_config import GROQ_API_KEY
import requests

class WritingAgent:
    def write_speech(self, summarized_notes: dict):
        print("Generating keynote speech dynamically using Groq API...")
        url = "https://api.groq.com/openai/v1/chat/completions"

        headers = {
            "Authorization": f"Bearer {GROQ_API_KEY}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": "llama-3.1-8b-instant",
            "messages": [
                {
                    "role": "system",
                    "content": "You are a professional speechwriter who creates engaging and well-structured keynote speeches."
                },
                {
                    "role": "user",
                    "content": f"Convert the following research summary into a well-structured keynote speech with an introduction, main points, and conclusion:\n\n{summarized_notes['summary_text']}"
                }
            ],
            "temperature": 0.8,
            "max_tokens": 2000
        }

        try:
            response = requests.post(url, json=payload, headers=headers)
            response.raise_for_status()
            result = response.json()
            return result["choices"][0]["message"]["content"]
        except Exception as e:
            print("Groq API error:", e)
            return summarized_notes["summary_text"]
