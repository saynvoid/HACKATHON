
def analyze_climate(rainfall, slope, change):

    score = 0

    if rainfall > 50:
        score += 1

    if slope > 30:
        score += 1

    if change:
        score += 1

    if score >= 3:
        risk = "High"
    elif score == 2:
        risk = "Elevated"
    else:
        risk = "Lower"

    return {
        "risk_level": risk,
        "score": score,
        "explanation": "Demo analysis from separate AI module."
    }
