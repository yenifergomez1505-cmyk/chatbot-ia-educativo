from openai import OpenAI
from core.config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)

# 🧠 BASE DE CONOCIMIENTO (REGLAS)
def local_bot(message: str):

    msg = message.lower()

    if "hola" in msg:
        return "Hola 👋, soy tu asistente educativo de programación"

    if "poo" in msg or "programación orientada a objetos" in msg:
        return "POO se basa en clases, objetos, encapsulación, herencia y polimorfismo."

    if "estructura de datos" in msg:
        return "Las estructuras de datos incluyen listas, pilas, colas, árboles y grafos."

    if "algoritmo" in msg:
        return "Un algoritmo es una secuencia de pasos para resolver un problema."

    return None  # si no sabe → pasa a IA


# 🤖 IA (FALLBACK)
def ai_response(message: str):
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": "Eres un tutor de ingeniería de sistemas. Explica claro y corto."
                },
                {
                    "role": "user",
                    "content": message
                }
            ]
        )

        return response.choices[0].message.content

    except Exception as e:
        return "Estoy teniendo problemas con la IA, intenta más tarde."


# 🚀 FUNCIÓN HÍBRIDA FINAL
def get_response(message: str):

    # 1. primero reglas
    local = local_bot(message)
    if local:
        return local

    # 2. luego IA
    return ai_response(message)