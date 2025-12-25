import google.generativeai as genai
from dotenv import load_dotenv
import os

from memory_manager import save_interview_record, save_strength, save_weakness
from tools import keyword_match_score, generate_score, improvement_tips,classify_strength_or_weakness,short_feedback

load_dotenv()
genai.configure(api_key = os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("models/gemini-2.5-flash")

def generate_question(role):
    prompt = f"""
    Act as a professional interviewer for the role: {role}.
    Ask for one realistic interview question.
    Do NOT include answers, hints, or explanations.
    Just ask the question.
    Do NOT repeat previous questions.
    Only ask technical questions.
    """

    response = model.generate_content(prompt)
    return response.text.strip()


def analyse_answer(role, answer, role_data):
    keywords = role_data["keywords"]
    difficulty = role_data["difficulty"]

    k_score = keyword_match_score(answer, keywords)

    final_score = generate_score(k_score, difficulty)

    improvements = improvement_tips(keywords, answer)

    brief = short_feedback(final_score)

    analysis_prompt = f"""

        You are an HR expert & senior interviewer.

        Candidate Answer:
        {answer}

        Score: {final_score}/10
        Strengths/Weaknesses based on keywords:
        {improvements}

        Provide:
        1. A short analysis (2-3 lines)
        2. One sentence on how a recruiter will perceive this answer.
        3. One actionable improvement tip.
        Make feedback helpful but not harsh.


    """
    ai_feedback = model.generate_content(analysis_prompt).text.strip()

    category = classify_strength_or_weakness(final_score)
    if category == "strength":
        save_strength(f"{role} - {brief}")

    else:
        save_weakness(f"{role} - {brief}")

    return {
        "score": final_score,
        "improvements": improvements,
        "brief_feedback": brief,
        "ai_feedback":ai_feedback
    }