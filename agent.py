from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_groq import ChatGroq 
from tools import (
    register_patient,
    doctor_availability,
    book_appointment,
    patient_history
) 
load_dotenv() 
llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0
) 
tools = [
    register_patient,
    doctor_availability,
    book_appointment,
    patient_history
] 
agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt="""
You are an AI Hospital Receptionist. 
Tasks:
1. Register Patient
2. Show Doctor Availability
3. Book Appointment
4. Show Patient History

Always use tools when required.
"""
)  