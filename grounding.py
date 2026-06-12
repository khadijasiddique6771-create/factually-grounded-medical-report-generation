def verify_finding(finding):

    threshold = 0.80

    if finding["confidence"] >= threshold:
        return True

    return False