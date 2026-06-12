def evaluate(findings):

    total = len(findings)

    verified = sum(
        1 for item in findings
        if item["confidence"] >= 0.80
    )

    rejected = total - verified

    return {

        "total_claims": total,

        "verified_claims": verified,

        "rejected_claims": rejected,

        "grounding_coverage":
            (verified / total) * 100,

        "hallucination_rate":
            (rejected / total) * 100
    }