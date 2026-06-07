from ollama import chat

response = chat(
    model="dimgambarai:v3",
    messages=[
        {
            "role": "user",
            "content": "halo apa kabar? keunggulan lu apa?",
        }
    ]
)

print(response.message.content)