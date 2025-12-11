"""
Example: Interactive Call Session
Allows you to interact with the agent in real-time
"""

from agent import AICallingAgent
import json


def run_interactive_session():
    """Run an interactive call session"""
    
    print("=" * 60)
    print("INTERACTIVE AI CALLING AGENT")
    print("=" * 60)
    print()
    
    # Get configuration
    print("Choose a language style:")
    print("1. Simple Hinglish")
    print("2. Pure Hindi")
    print("3. Indian English")
    print("4. Tamil")
    print("5. Kannada")
    
    choice = input("\nEnter choice (1-5): ").strip()
    
    language_map = {
        "1": "simple Hinglish",
        "2": "pure Hindi",
        "3": "Indian English",
        "4": "Tamil",
        "5": "Kannada"
    }
    
    language_style = language_map.get(choice, "simple Hinglish")
    
    print("\nChoose a call purpose:")
    print("1. Schedule appointment")
    print("2. Payment reminder")
    print("3. Feedback collection")
    print("4. Order confirmation")
    
    purpose_choice = input("\nEnter choice (1-4): ").strip()
    
    purpose_map = {
        "1": ("Schedule a follow-up appointment", {
            "customer_name": "User",
            "appointment_date": "2025-12-15",
            "service": "Consultation"
        }),
        "2": ("Discuss pending payment", {
            "customer_name": "User",
            "amount": "5000",
            "due_date": "2025-12-10"
        }),
        "3": ("Collect feedback on recent service", {
            "customer_name": "User",
            "service": "Service",
            "service_date": "2025-12-05"
        }),
        "4": ("Confirm your recent order", {
            "customer_name": "User",
            "order_id": "ORD123456",
            "product": "Product",
            "delivery_date": "2025-12-12"
        })
    }
    
    call_purpose, context_json = purpose_map.get(
        purpose_choice,
        ("General inquiry", {"customer_name": "User"})
    )
    
    # Initialize agent
    agent = AICallingAgent(
        language_style=language_style,
        call_purpose=call_purpose,
        context_json=context_json
    )
    
    print("\n" + "=" * 60)
    print("CALL STARTED")
    print("=" * 60)
    print("(Type 'quit' or 'exit' to end the call)")
    print()
    
    # Interactive loop
    while not agent.is_call_ended():
        user_input = input("You: ").strip()
        
        if user_input.lower() in ['quit', 'exit', 'bye']:
            response = agent.process_message("bye")
            print(f"Agent: {response}")
            break
        
        if not user_input:
            continue
        
        response = agent.process_message(user_input)
        print(f"Agent: {response}")
        print()
    
    # Print summary
    print("\n" + "=" * 60)
    print("CALL SUMMARY")
    print("=" * 60)
    print(agent.get_summary_json())
    print()


if __name__ == "__main__":
    try:
        run_interactive_session()
    except KeyboardInterrupt:
        print("\n\nCall interrupted by user.")
    except Exception as e:
        print(f"\nError: {e}")
