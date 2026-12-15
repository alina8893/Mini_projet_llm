SYSTEM_PROMPT = "Tu es un assistant pédagogique. Explique simplement, avec des exemples."

MODELS = [
    "openai/gpt-oss-120b",  
    "openai/gpt-oss-20b",
    "llama-3.1-8b-instant",
]

def ask_llm(message, system_prompt=...):
    messages = [
        {
            "role": "system",
            "content": system_prompt
        },
        {
            "role": "user",
            "content": message
        },
    ]

    def ask_llm(message=None,
            system_prompt=SYSTEM_PROMPT,
            max_tokens=1000,
            history=None):
         if history is None:
            history = [{"role": "user",
                    "content": message}]

    messages = [{"role": "system",
        "content": system_prompt}] + history

    for model in MODELS:
        ...  # la boucle reste identique
