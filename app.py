from image_analyzer import analyze_image
from evidence_logger import save_log
from data_loader import (
    load_patient_history,
    load_previous_report
)
from grounding_engine import build_evidence
from evaluation import evaluate

history = load_patient_history()

previous_report = load_previous_report()

findings = analyze_image()

evidence = build_evidence(findings)

save_log(findings)

metrics = evaluate(findings)

print("\n==============================")
print("FACTUALLY GROUNDED REPORT")
print("==============================")

print(f"\nAge: {history['age']}")
print(f"Gender: {history['gender']}")

print("\nSymptoms:")

for symptom in history["symptoms"]:
    print("-", symptom)

print("\nPrevious Report:")
print(previous_report)

print("\nFindings:")

for item in evidence:

    if item["confidence"] >= 0.80:

        print(
            f"- {item['claim']}"
        )

        print(
            f"  Evidence: "
            f"{item['source_file']} "
            f"({item['region']})"
        )

    else:

        print(
            "- Finding rejected "
            "due to insufficient evidence"
        )

print("\nEvaluation Metrics")

for key, value in metrics.items():

    print(
        f"{key}: {value}"
    )