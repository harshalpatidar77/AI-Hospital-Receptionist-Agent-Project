# AI Hospital Receptionist Agent

An AI-powered Hospital Receptionist Agent that automates common hospital front-desk operations using Large Language Models (LLMs) and intelligent tool calling. 
The assistant helps patients with registration, doctor availability, appointment booking, patient information retrieval, and hospital FAQs while storing data in a lightweight JSON database.

## Features

- AI-powered Hospital Receptionist
- Patient Registration
- Doctor Availability Check
- Appointment Booking
- Patient Information Retrieval
- Hospital FAQ Support
- JSON Database Memory
- LLM-powered Intent Classification
- Natural Language Interaction
- Lightweight & Easy to Deploy


## Project Structure

```
AI-Hospital-Receptionist-Agent/
│
├── app.py
├── agent.py
├── router.py
├── tools.py
├── memory.py
├── requirements.txt
├── .env
│
├── patients.json
├── doctors.json
├── appointments.json
│
├── prompts/
│   └── system_prompt.txt
│
├── utils/
│   ├── helper.py
│   └── validator.py
│
└── README.md
```

---



## Tech Stack

Programming Language  - Python

Frameworks - LangChain

Database - JSON

## Functionalities

1. Patient Registration

- Register new patients
- Automatically generate Patient IDs
- Store patient information in JSON database 

2. Doctor Availability

- View available doctors
- Check doctor specialization
- Display available appointment slots 

3. Appointment Booking

- Book appointments using Patient ID
- Validate doctor availability
- Validate appointment slot
- Automatically generate Appointment IDs

4.  Patient Information

- Retrieve patient details using Patient ID
- Display patient profile
- Access stored patient records

5.  Hospital FAQ

- Answer common hospital-related questions
- General hospital assistance
- Basic patient guidance


## Workflow

```
            User Query
                 │
                 ▼
      LLM Intent Classifier
                 │
     ┌───────────┼────────────┐
     │           │            │
     ▼           ▼            ▼
Patient      Doctor      Appointment
Registration Availability   Booking
     │           │            │
     └───────────┼────────────┘
                 │
                 ▼
          JSON Database
                 │
                 ▼
          Response to User
```

---




## JSON Database

The project uses lightweight JSON files instead of SQL databases.

### Patients Database

Stores:

- Patient ID
- Name
- Age
- Gender
- Phone Number

---

### Doctors Database

Stores:

- Doctor Name
- Specialization
- Available Slots

### Appointments Database

Stores:

- Appointment ID
- Patient ID
- Doctor Name
- Appointment Slot


### Example Queries

1.  Patient Registration

- Register a new patient named Harshal, age 22, gender Male, phone number 9876543210.
- Register Priya Sharma, age 28, female, phone 9876543211.

2.  Doctor Availability

- Show available doctors.
- Which doctors are available today?
- Display doctor availability.

3.  Appointment Booking

- Book an appointment for patient P1 with Dr Sharma at 10:00 AM.
- Schedule an appointment for patient P2 with Dr Patel at 01:00 PM.
- Book my appointment with Dr Verma at 02:00 PM for patient P3.

4.  Patient Information

- Show patient details for P1.
- Retrieve patient information for P2.
- Display patient history of P3.

5. Hospital FAQs

- What are the hospital working hours?
- How can I book an appointment?
- Do I need to carry any documents for registration?
- What services are available?




# Use Cases

- AI Hospital Receptionist
- Hospital Front Desk Automation
- Appointment Management System
- Patient Registration System
- Healthcare Information Assistant
- Medical Reception Automation
- Clinic Management Assistant
- Patient Support Chatbot


# Future Improvements

- Conversation Memory
- Multi-turn Conversations
- Medical History Management
- Prescription Management
- Appointment Cancellation & Rescheduling
- Doctor Recommendation System
- Email & SMS Appointment Notifications
- Voice-based Receptionist
- Multi-language Support
- Authentication & Patient Login
- Admin Dashboard
- Database Integration (MySQL/PostgreSQL)
- RAG-based Hospital Knowledge Base
- MCP Server Integration
- LangGraph Multi-Agent Workflow

# Author
Harshal Patidar
