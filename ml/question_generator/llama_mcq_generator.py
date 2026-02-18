import ollama

def generate_mcq(text, num_questions=1):
    prompt = f"""
You are an exam question generator.

From the text below, generate EXACTLY {num_questions} multiple choice question(s).

Rules:
- Each question must have 4 options (A, B, C, D)
- Clearly specify the correct answer
- Output strictly in JSON (array of objects)

Text:
{text}

Output format:
[
  {{
    "question": "",
    "options": {{
      "A": "",
      "B": "",
      "C": "",
      "D": ""
    }},
    "answer": ""
  }}
]
"""

    response = ollama.chat(
        model="llama3:8b",
        messages=[{"role": "user", "content": prompt}],
        options={"temperature": 0.2}
    )

    return response["message"]["content"]
