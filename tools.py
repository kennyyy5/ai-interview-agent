def keyword_match_score(answer, keywords):
    answer = answer.lower()
    matched = sum(1 for k in keywords if k.lower() in answer)
    return matched


def generate_score(keyword_score, difficulty="medium"):
    base = keyword_score * 2
    
    if difficulty == "hard":
        base -= 1
    elif difficulty == "easy":
        base += 1

    return max(1, min(10, base))


def improvement_tips(keywords, answer):
    answer = answer.lower()
    missing = [k for k in keywords if k.lower() not in answer]
    if not missing:
        return "Great job! You covered all the important poitns."

    missing_list = ", ".join(missing)
    return f"You missed these important concepts: {missing_list}. Try including them next time."


def classify_strength_or_weakness(score):
    if score >= 7:
        return "strength"
    return "weakness"


def short_feedback(score):
    if score >= 8:
        return "Excellent answer with strong clarity!"
    elif score >= 6:
        return "Good answer, but can be more detailed."
    elif score >= 4:
        return "Decent attempt, but lacking key concepts."
    else: 
        return "Weak answer. Needs major improvement."