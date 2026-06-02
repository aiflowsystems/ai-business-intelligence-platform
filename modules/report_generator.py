def generate_report(
    business_summary,
    insights,
    recommendations
):
    report = f"""AI Business Intelligence Report

BUSINESS SUMMARY
================

Total Departments: {business_summary['total_departments']}
Average Score: {business_summary['average_score']}
High Performing Departments: {business_summary['high_performing']}
Low Performing Departments: {business_summary['low_performing']}

BUSINESS INSIGHTS
================
"""

    for insight in insights:
        report += f"\n- {insight}"

    report += "\n\nRECOMMENDATIONS\n===============\n"

    for recommendation in recommendations:
        report += f"\n- {recommendation}"

    return report