
import requests
import os

def get_llm_response(prompt: str, model="gpt-4.1-mini"):
    url = "https://api.openai.com/v1/responses"
    headers = {
        "Authorization": "Bearer " + os.environ["OPENAI_API_KEY"]
    }
    data = {"model": model, "input": prompt}
    response = requests.post(url, headers=headers, json=data)
    response.raise_for_status()
    result = response.json()
    return result["output"][0]["content"][0]["text"]
