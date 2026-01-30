import os
from dotenv import load_dotenv

load_dotenv()

def ask_llm(context, question):
    try:
        from openai import OpenAI

        client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

        prompt = f"""
Context:
{context}

User Question:
{question}

Answer clearly.
"""

        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3
        )

        return response.choices[0].message.content

    except Exception:
        return f"Mock AI: Based on the uploaded document, this system can retrieve relevant content and answer questions like: '{question}'."
