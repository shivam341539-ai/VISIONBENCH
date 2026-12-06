
import re

def evaluate_answer(ai_answer, correct_answer):

    if not ai_answer:
        return False

    ai_answer = ai_answer.strip().lower()
    correct_answer = correct_answer.strip().lower()

    # Remove common punctuation
    ai_answer = re.sub(r"[^\w\s]", "", ai_answer)
    correct_answer = re.sub(r"[^\w\s]", "", correct_answer)

    # Check whether the verified answer appears in AI response
    return correct_answer in ai_answer.split()
