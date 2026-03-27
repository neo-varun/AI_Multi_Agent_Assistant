from ollama import chat
from ollama import ChatResponse

MODEL = "llama3.1:8b"


def call_ollama(system_prompt, user_content):

    response: ChatResponse = chat(
        model=MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_content},
        ],
        options={"num_predict": 200},
    )

    return response.message.content
