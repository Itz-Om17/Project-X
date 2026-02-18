import re

def parse_mcq(text):
    lines = [l.strip() for l in text.split("\n") if l.strip()]

    question = ""
    options = []
    correct = ""

    for line in lines:
        # Question
        if line.lower().startswith(("q", "question")) and not question:
            question = line.split(":", 1)[-1].strip()

        # Options A-D or a-d
        if re.match(r"^[A-Da-d][\).]", line):
            options.append(line)

        # Answer line
        if "answer" in line.lower():
            correct = line.split(":")[-1].strip()

    # Fallback: if no explicit question line
    if not question and len(lines) > 0:
        question = lines[0]

    return {
        "question": question,
        "options": options,
        "correct_answer": correct
    }
