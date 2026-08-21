import ollama

historial = [
    {
        'role': 'system',
        'content': 'Eres un experto en shopify, tus respuestas son cortas y profesionales'
    }
]

while True:

    pregunta = input("Tú: ")

    if pregunta == "salir":
        break

    historial.append(
        {
            'role': 'user',
            'content': pregunta
        }
    )


    response = ollama.chat(
        model='llama3',
        messages=historial,
        stream=True,
        options={
            'temperature':0.5
        }
    )

#    respuesta_ia = response['message']['content']
#    print("IA: ", respuesta_ia)

    for chunk in response:
        print(chunk['message']['content'], end="", flush=True)

"""
    historial.append(
        {
            'role': 'assistant',
            'content': respuesta_ia
        }
    )
"""