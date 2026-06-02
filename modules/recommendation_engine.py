def generate_recommendations(departments):
    recommendations = []

    for department in departments:
        name = department["department"]
        score = int(department["performance_score"])

        if score >= 85:
            recommendations.append(
                f"Maintain strong performance in {name}."
            )

        elif score < 75:
            recommendations.append(
                f"Review performance gaps and improvement opportunities in {name}."
            )

    return recommendations