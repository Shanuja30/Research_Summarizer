from utils.env_config import GROQ_API_KEY
import requests

class SummarizeAgent:
    def summarize(self, clean_data: dict):
        print("Summarizing each source using Groq API...")
        if not clean_data.get("sources"):
            return {"topic": clean_data["topic"], "source_summaries": []}

        url = "https://api.groq.com/openai/v1/chat/completions"
        headers = {
            "Authorization": f"Bearer {GROQ_API_KEY}",
            "Content-Type": "application/json"
        }
        
        source_summaries = []
        
        for idx, source in enumerate(clean_data["sources"], 1):
            print(f"Summarizing source {idx}/{len(clean_data['sources'])}: {source.get('title', 'Unknown')}")
            
            payload = {
                "model": "llama-3.1-8b-instant",
                "messages": [
                    {
                        "role": "system",
                        "content": "You are a helpful assistant that summarizes research content concisely and accurately, focusing on key points and main ideas."
                    },
                    {
                        "role": "user",
                        "content": f"Please provide a concise summary of the following research content:\n\n{source.get('content', '')}"
                    }
                ],
                "temperature": 0.7,
                "max_tokens": 500
            }

            try:
                response = requests.post(url, json=payload, headers=headers)
                response.raise_for_status()
                result = response.json()
                summary = result["choices"][0]["message"]["content"]
                
                source_summaries.append({
                    "title": source.get("title", "Unknown Source"),
                    "url": source.get("url", ""),
                    "summary": summary
                })
            except Exception as e:
                print(f"Groq API error for source {idx}:", e)
                # Fallback: use first 300 chars of content as summary
                content = source.get("content", "")
                source_summaries.append({
                    "title": source.get("title", "Unknown Source"),
                    "url": source.get("url", ""),
                    "summary": content[:300] + "..." if len(content) > 300 else content
                })
        
        return {"topic": clean_data["topic"], "source_summaries": source_summaries}
