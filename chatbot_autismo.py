import requests

API_KEY = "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"
MODEL = "meta-llama/llama-3-8b-instruct"

def chatbot(pergunta):
    url = "https://openrouter.ai/api/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": MODEL,
        "messages": [
            {
                "role": "system",
                "content": (
                    "Você é um assistente educativo e acolhedor que responde dúvidas "
                    "gerais sobre o Transtorno do Espectro Autista (TEA). "
                    "Use linguagem clara, respeitosa e empática. "
                    "Nunca faça diagnóstico e deixe claro que não substitui "
                    "profissionais de saúde."
                )
            },
            {
                "role": "user",
                "content": pergunta
            }
        ],
        "temperature": 0.5
    }

    response = requests.post(url, headers=headers, json=data)
    return response.json()["choices"][0]["message"]["content"]

print("💙 Chatbot sobre Autismo")
print("Digite 'sair' para encerrar.\n")

while True:
    user = input("Você: ")
    if user.lower() == "sair":
        print("Bot: Estou aqui sempre que precisar 💙")
        break
    print("Bot:", chatbot(user))
