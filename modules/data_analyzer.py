def analyze_business_data(departments):
    total_departments = len(departments)
    total_score = 0
    high_performing = 0
    low_performing = 0

    for department in departments:
        score = int(department["performance_score"])
        total_score += score

        if score >= 80:
            high_performing += 1

        if score < 75:
            low_performing += 1

    average_score = round(total_score / total_departments, 1)

    return {
        "total_departments": total_departments,
        "average_score": average_score,
        "high_performing": high_performing,
        "low_performing": low_performing
    }