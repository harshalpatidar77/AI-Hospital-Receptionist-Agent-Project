# Project name: AI Hospital Receptionist Agent 
# Features : Patient registration, Appointment booking, Doctor availability check, Medical history retrieval, 
# FAQ answering, JSON database memory. 
# Tech Stack : Python, LangChain, Groq/OpenAI, JSON.  
from agent import agent 
print("=" * 50)
print("AI HOSPITAL RECEPTIONIST")
print("=" * 50) 
while True: 
    query = input("\nUser: ") 
    if query.lower() == "exit":
        break 
    try: 
        result = agent.invoke(
            {
                "messages": [
                    {
                        "role": "user",
                        "content": query
                    }
                ]
            }
        ) 
        print("\nAssistant:")
        print(result["messages"][-1].content) 
    except Exception as e:
        print("Error:", e)   