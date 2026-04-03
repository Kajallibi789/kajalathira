# llm.py

import requests

conversation_history = []

def query_llm(prompt):
    global conversation_history

    conversation_history.append(f"User: {prompt}")

    full_prompt = "\n".join(conversation_history)

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3",
            "prompt": full_prompt,
            "stream": False
        }
    )

    # raise HTTP error early if the API call failed
    response.raise_for_status()

    data = response.json()

    if isinstance(data, dict):
        if "response" in data:
            reply = data["response"]
        elif "text" in data:
            reply = data["text"]
        elif "result" in data:
            reply = data["result"]
        else:
            raise KeyError(f"Expected one of ['response','text','result'] in JSON, got: {list(data.keys())}")
    else:
        raise ValueError(f"Unexpected response format from LLM API: {type(data).__name__}")

    conversation_history.append(f"Assistant: {reply}")

    return reply