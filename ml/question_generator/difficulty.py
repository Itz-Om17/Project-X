def apply_difficulty(question, level):
    level = level.lower()

    if level == "easy":
        return f"What is {question}?"
    elif level == "medium":
        return f"Explain {question}."
    elif level == "hard":
        return f"Analyze and justify: {question}."
    else:
        return question
def mcq_prompt_by_difficulty(context, level):
    return (
        "You are an exam MCQ generator.\n"
        "Generate ONLY ONE multiple choice question.\n"
        "Do NOT generate a list.\n"
        "Do NOT generate more than one question.\n\n"
        "Rules:\n"
        "- Exactly ONE question\n"
        "- Exactly four options labeled A, B, C, D\n"
        "- Exactly one correct answer\n\n"
        f"Text:\n{context}\n\n"
        "Output strictly in this format:\n"
        "Question:\n"
        "A.\n"
        "B.\n"
        "C.\n"
        "D.\n"
        "Answer:"
    )
