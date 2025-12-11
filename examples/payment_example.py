"""
Example: Payment Reminder Call
Demonstrates a payment reminder scenario
"""

from agent import AICallingAgent


def run_payment_scenario():
    """Run payment reminder scenario"""
    
    # Initialize agent
    agent = AICallingAgent(
        language_style="simple Hinglish",
        call_purpose="Discuss pending payment",
        context_json={
            "customer_name": "Priya",
            "amount": "5000",
            "due_date": "2025-12-10",
            "invoice_number": "INV-2025-001"
        }
    )
    
    print("=" * 60)
    print("PAYMENT REMINDER CALL SIMULATION")
    print("=" * 60)
    print()
    
    # Simulate conversation
    conversation = [
        "Hello?",
        "Haan, main sun rahi hoon",
        "Achha, kitna pending hai?",
        "Thik hai, main kal payment kar dungi"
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
    run_payment_scenario()
