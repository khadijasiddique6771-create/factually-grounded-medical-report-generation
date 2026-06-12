from grounding import verify_finding

def generate_report(findings):

    report = []

    for finding in findings:

        if verify_finding(finding):

            report.append(
                f"{finding['finding']} detected "
                f"(Evidence: {finding['region']})"
            )

        else:

            report.append(
                f"Unable to verify "
                f"{finding['finding']} "
                f"due to insufficient evidence."
            )

    return report