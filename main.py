from ollama import chat

path = input("Nama file gambarmu apa: ")

response = chat(
    model="dimgambarai:v3",
    messages=[
        {
            "role": "user",
            "content": "Ini gambar apa ya?",
            "images": [path]
        }
    ]
)

print(response.message.content)