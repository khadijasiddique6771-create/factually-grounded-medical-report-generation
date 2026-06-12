import json

def load_patient_history():

    with open("../data/patient_history.json", "r") as f:
        return json.load(f)

def load_previous_report():

    with open("../data/previous_report.txt", "r") as f:
        return f.read()