import requests

url = "http://localhost:11434/api/generate"

def reponse(prompt):
    payload = {
        "model": "deepseek-ocr",
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(url, json=payload)
    return (response.json()["response"])
