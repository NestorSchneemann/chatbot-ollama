import ollama
from langchain_community.document_loaders import PyPDFLoader
#from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

# Cargar embeddings
embedding = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)
print("Embeddings cargados correctamente.")

# Cargar documentos
loader = PyPDFLoader("Seguro de viaje - Nestor.pdf")
documents = loader.load()

# Crear el chroma_db

vectorstore = Chroma.from_documents(
    documents,
    embedding,
    persist_directory="./chroma_db"
)


# Conectar a ChromaDB
vectorstore = Chroma(
    persist_directory="./chroma_db",
    embedding_function=embedding
)
print("ChromaDB conectada correctamente.")


while True:
    pregunta = input("\nTú: ")
    if pregunta == "salir":
        print("Saliendo...")
        break

    # Buscar contexto relevante
    results = vectorstore.similarity_search(
        pregunta,
        k=3
    )

    # Construir contexto
    contexto = "\n".join(
        [doc.page_content for doc in results]
    )

    # Crear prompt RAG
    prompt = f"""
    Responde usando SOLO la información del contexto.

    Contexto:
    {contexto}

    Pregunta:
    {pregunta}
    """

    # Enviar al LLM
    response = ollama.chat(
        model='llama3',
        messages=[
            {
                'role': 'user',
                'content': prompt
            }
        ]
    )

    respuesta = response['message']['content']
    print("\nIA:\n")
    print(respuesta)