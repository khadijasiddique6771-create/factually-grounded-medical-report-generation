import csv

def save_log(findings):

    with open(
        "../outputs/evidence_log.csv",
        "w",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "Claim",
            "SourceFile",
            "Region",
            "Confidence",
            "Status"
        ])

        for item in findings:

            status = (
                "Verified"
                if item["confidence"] >= 0.80
                else "Rejected"
            )

            writer.writerow([
                item["finding"],
                "sample_xray.jpg",
                item["region"],
                item["confidence"],
                status
            ])