def hallucination_rate(findings):

    total = len(findings)

    unsupported = sum(
        1
        for item in findings
        if item["confidence"] < 0.80
    )

    return (unsupported / total) * 100