def build_evidence(findings):

    evidence = []

    for item in findings:

        evidence.append({

            "claim": item["finding"],

            "source_type": "Chest X-Ray",

            "source_file": "sample_xray.jpg",

            "region": item["region"],

            "confidence": item["confidence"]
        })

    return evidence