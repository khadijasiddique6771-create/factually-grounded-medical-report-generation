from PIL import Image
import numpy as np

def analyze_image():

    image = Image.open("../data/sample_xray.jpg")

    gray = image.convert("L")

    arr = np.array(gray)

    brightness = arr.mean()

    findings = []

    if brightness > 150:

        findings.append({
            "finding": "Possible Cardiomegaly",
            "confidence": 0.90,
            "region": "Heart Region"
        })

    elif brightness > 100:

        findings.append({
            "finding": "Possible Mild Abnormality",
            "confidence": 0.82,
            "region": "Central Chest"
        })

    else:

        findings.append({
            "finding": "Uncertain Finding",
            "confidence": 0.45,
            "region": "Unknown"
        })

    return findings