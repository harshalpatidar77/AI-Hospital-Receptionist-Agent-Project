# Ye file JSON data ko read/write karegi. 
import json
import os 
PATIENTS_FILE = "patients.json"
DOCTORS_FILE = "doctors.json"
APPOINTMENTS_FILE = "appointments.json" 
def load_json(file_path):
    if os.path.exists(file_path):
        with open(file_path, "r") as f:
            return json.load(f)
    return {}
def save_json(file_path, data):
    with open(file_path, "w") as f:
        json.dump(data, f, indent=4) 
def load_patients():
    return load_json(PATIENTS_FILE) 
def save_patients(data):
    save_json(PATIENTS_FILE, data) 
def load_doctors():
    return load_json(DOCTORS_FILE) 
def save_doctors(data):
    save_json(DOCTORS_FILE, data) 
def load_appointments():
    return load_json(APPOINTMENTS_FILE) 
def save_appointments(data):
    save_json(APPOINTMENTS_FILE, data)      