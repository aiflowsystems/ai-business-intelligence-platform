import csv
import json
from pathlib import Path
from modules.data_analyzer import analyze_business_data
from modules.insight_generator import generate_insights
from modules.recommendation_engine import generate_recommendations
from modules.report_generator import generate_report

with open("config.json", "r", encoding="utf-8") as file:
    config = json.load(file)

output_folder = config["output_folder"]

Path(output_folder).mkdir(exist_ok=True)

departments = []

with open("business_data.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        departments.append(row)

business_summary = analyze_business_data(departments)
insights = generate_insights(departments)
recommendations = generate_recommendations(departments)
report = generate_report(business_summary, insights, recommendations)

print("AI Business Intelligence Platform")
print("=================================")
print()

print(
    f"Departments loaded: "
    f"{len(departments)}"
)

for department in departments:
    print(
        f"{department['department']} - "
        f"{department['performance_score']}"
    )

print()
print("BUSINESS SUMMARY")
print("----------------")
print(f"Total Departments: {business_summary['total_departments']}")
print(f"Average Score: {business_summary['average_score']}")
print(f"High Performing Departments: {business_summary['high_performing']}")
print(f"Low Performing Departments: {business_summary['low_performing']}")

print()
print("BUSINESS INSIGHTS")
print("-----------------")

for insight in insights:
    print(insight)

print()
print("RECOMMENDATIONS")
print("---------------")

for recommendation in recommendations:
    print(recommendation)

report_file = Path(output_folder) / config["report_file"]

with open(report_file, "w", encoding="utf-8") as file:
    file.write(report)

print()
print(
    f"Business intelligence report generated: "
    f"{report_file}"
)
