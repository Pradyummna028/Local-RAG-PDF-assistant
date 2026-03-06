import requests
import json

def generate_answer(context, question):

    prompt = f"""
You are a document QA assistant.

Rules:
- Answer ONLY from context
- If answer not present say: Not found in document
- Keep answer under 5 sentences

Context:
{context}

Question:
{question}

Answer:
"""

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "phi3:mini",
            "prompt": prompt,
            "stream": True,
            "options": {"temperature": 0.2}
        },
        stream=True
    )

    for line in response.iter_lines():
        if line:
            data = json.loads(line)
            yield data.get("response", "")