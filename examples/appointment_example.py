"""
Example: Appointment Confirmation Call
Demonstrates a typical appointment confirmation scenario
"""

from agent import AICallingAgent


def run_appointment_scenario():
    """Run appointment confirmation scenario"""
    
    # Initialize agent
    agent = AICallingAgent(
        language_style="simple Hinglish",
        call_purpose="Schedule a follow-up appointment",
        context_json={
            "customer_name": "Rahul",
            "appointment_date": "2025-12-15",
            "service": "Health checkup",
            "doctor_name": "Dr. Sharma"
        }
    )
    
    print("=" * 60)
    print("APPOINTMENT CONFIRMATION CALL SIMULATION")
    print("=" * 60)
    print()
    
    # Simulate conversation
    conversation = [
        "Hello?",
        "Haan, boliye",
        "Haan, main available hoon",
        "Thik hai, confirm kar dijiye"
    ]
    
    for i, user_message in enumerate(conversation, 1):
        print(f"User: {user_message}")
        
        response = agent.process_message(user_message)
        print(f"Agent: {response}")
        print()
        
        if agent.is_call_ended():
            break
    
    # Print summary
    print("=" * 60)
    print("CALL SUMMARY")
    print("=" * 60)
    print(agent.get_summary_json())
    print()


if __name__ == "__main__":
    run_appointment_scenario()
