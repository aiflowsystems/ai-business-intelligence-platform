def generate_insights(departments):
    insights = []

    for department in departments:
        score = int(department["performance_score"])

        if score >= 85:
            insights.append(
                f"{department['department']} is performing strongly."
            )

        elif score < 70:
            insights.append(
                f"{department['department']} requires improvement."
            )

    return insights