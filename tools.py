from langchain.tools import tool
from memory import * 
# REGISTER PATIENT 
@tool
def register_patient(details: str): 
    """
    Register patient.
    Format:
    name,age,gender,phone
    """ 
    try: 
        name, age, gender, phone = details.split(",") 
        patients = load_patients() 
        patient_id = f"P{len(patients)+1}" 
        patients[patient_id] = {
            "name": name.strip(),
            "age": age.strip(),
            "gender": gender.strip(),
            "phone": phone.strip()
        } 
        save_patients(patients) 
        return f"Patient Registered Successfully. ID = {patient_id}" 
    except Exception as e: 
        return str(e)  
# DOCTOR AVAILABILITY 
@tool
def doctor_availability(dummy: str = ""): 
    """Show available doctors""" 
    doctors = load_doctors() 
    result = "" 
    for doctor, info in doctors.items(): 
        result += (
            f"\n{doctor}"
            f"\nSpecialization: {info['specialization']}"
            f"\nSlots: {info['available_slots']}\n"
        ) 
    return result 
# BOOK APPOINTMENT 
@tool
def book_appointment(data: str):
    """
    Format:
    patient_id,doctor_name,slot
    """ 
    try: 
        patient_id, doctor, slot = data.split(",") 
        appointments = load_appointments() 
        appointment_id = f"A{len(appointments)+1}" 
        appointments[appointment_id] = { 
            "patient_id": patient_id.strip(), 
            "doctor": doctor.strip(), 
            "slot": slot.strip()
        } 
        save_appointments(appointments) 
        return f"Appointment Booked Successfully. ID={appointment_id}" 
    except Exception as e: 
        return str(e) 
# PATIENT HISTORY 
@tool
def patient_history(patient_id: str): 
    """Get patient details""" 
    patients = load_patients() 
    if patient_id in patients: 
        return str(patients[patient_id]) 
    return "Patient Not Found"  
