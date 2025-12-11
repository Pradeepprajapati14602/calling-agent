"""
Example: Using Mobile Numbers in Calls
Demonstrates how to include phone numbers in call scenarios
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from incoming_call import simulate_incoming_call


def call_with_mobile_number():
    """Example of call with mobile number"""
    
    print("=" * 60)
    print("EXAMPLE: Call with Mobile Number")
    print("=" * 60)
    print()
    
    # Scenario with mobile number
    scenario = {
        "language_style": "simple Hinglish",
        "call_purpose": "Appointment reminder",
        "context_json": {
            "customer_name": "Rajesh Kumar",
            "phone": "+91 9876543210",  # Mobile number
            "appointment_date": "2025-12-20",
            "service": "Dental checkup",
            "doctor_name": "Dr. Patel"
        }
    }
    
    # Simulate the call
    simulate_incoming_call(scenario)


def call_with_custom_number():
    """Example with custom number input"""
    
    print("\n" + "=" * 60)
    print("CUSTOM MOBILE NUMBER EXAMPLE")
    print("=" * 60)
    
    # Get mobile number from user
    print("\nEnter mobile number (with or without +91):")
    mobile = input("> ").strip()
    
    # Format the number
    if not mobile.startswith("+"):
        if mobile.startswith("91"):
            mobile = "+" + mobile
        else:
            mobile = "+91" + mobile
    
    print(f"\nFormatted number: {mobile}")
    
    # Create scenario
    scenario = {
        "language_style": "simple Hinglish",
        "call_purpose": "Payment reminder",
        "context_json": {
            "customer_name": "Customer",
            "phone": mobile,
            "amount": "5000",
            "due_date": "2025-12-15"
        }
    }
    
    # Simulate call
    print(f"\nIncoming call from {mobile}...")
    input("Press ENTER to continue...")
    
    simulate_incoming_call(scenario)


def bulk_calls_example():
    """Example of multiple calls with different numbers"""
    
    print("\n" + "=" * 60)
    print("BULK CALLS EXAMPLE")
    print("=" * 60)
    
    # List of calls to make
    calls = [
        {
            "name": "Rahul",
            "phone": "+91 9876543210",
            "purpose": "Appointment confirmation"
        },
        {
            "name": "Priya",
            "phone": "+91 9988776655",
            "purpose": "Payment reminder"
        },
        {
            "name": "Amit",
            "phone": "+91 8877665544",
            "purpose": "Feedback collection"
        }
    ]
    
    print(f"\n{len(calls)} calls scheduled:\n")
    
    for idx, call in enumerate(calls, 1):
        print(f"{idx}. {call['name']} ({call['phone']}) - {call['purpose']}")
    
    print("\nNote: In production, you would loop through and simulate each call")
    print("For demo, we'll just show the first call...\n")
    
    input("Press ENTER to receive first call...")
    
    # Simulate first call
    scenario = {
        "language_style": "simple Hinglish",
        "call_purpose": calls[0]['purpose'],
        "context_json": {
            "customer_name": calls[0]['name'],
            "phone": calls[0]['phone'],
            "appointment_date": "2025-12-20"
        }
    }
    
    simulate_incoming_call(scenario)


if __name__ == "__main__":
    print("\n" + "=" * 60)
    print("MOBILE NUMBER EXAMPLES")
    print("=" * 60)
    print("\nSelect an example:")
    print("1. Call with mobile number")
    print("2. Custom number input")
    print("3. Bulk calls example")
    
    choice = input("\nEnter choice (1-3): ").strip()
    
    if choice == "1":
        call_with_mobile_number()
    elif choice == "2":
        call_with_custom_number()
    elif choice == "3":
        bulk_calls_example()
    else:
        print("Invalid choice!")
