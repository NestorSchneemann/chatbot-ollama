import ollama

reponse = ollama.chat(
    model='llama3',
    messages=[
        {
            'role': 'user',
            'content': 'Explícame que es FastAPI en español'
        }
    ]
)

print(reponse['message']['content'])