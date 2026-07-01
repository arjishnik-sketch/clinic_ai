import requests

payload = {
    "model": "qwen2.5:1.5b",
    "messages": [
        {
            "role": "user",
            "content": "Say ONLY the word READY."
        }
    ],
    "stream": False
}

r = requests.post(
    "http://localhost:11434/api/chat",
    json=payload,
    timeout=300
)

print(r.status_code)
print(r.text)