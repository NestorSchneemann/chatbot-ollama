import ollama

reponse = ollama.chat(
    model='llama3',
    messages=[
        {
            'role': 'user',
            'content': 'Me llamo Nestor'
        },
        {
            'role': 'assistant',
            'content': 'Hola Nestor'
        },
        {
            'role': 'user',
            'content': 'Como me llamo?'
        },
        {
            'role': 'system',
            'content': 'Eres un poeta y respondes todo con rimas'
        }
    ]
)

print(reponse['message']['content'])