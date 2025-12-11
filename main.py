"""
Main Entry Point for AI Calling Agent
Run this file to start the agent with a demo scenario
"""

from agent import AICallingAgent
from colorama import init, Fore, Style
import json

# Initialize colorama for colored terminal output
init(autoreset=True)


def print_header(text: str):
    """Print a colored header"""
    print(f"\n{Fore.CYAN}{'=' * 60}")
    print(f"{Fore.CYAN}{text.center(60)}")
    print(f"{Fore.CYAN}{'=' * 60}\n")


def print_agent(message: str):
    """Print agent message in green"""
    print(f"{Fore.GREEN}Agent: {Style.BRIGHT}{message}")


def print_user(message: str):
    """Print user message in yellow"""
    print(f"{Fore.YELLOW}User: {message}")


def print_summary(summary_json: str):
    """Print call summary in blue"""
    print(f"\n{Fore.BLUE}{'=' * 60}")
    print(f"{Fore.BLUE}CALL SUMMARY")
    print(f"{Fore.BLUE}{'=' * 60}")
    print(f"{Fore.BLUE}{summary_json}")


def run_demo():
    """Run a demo call scenario"""
    
    print_header("AI CALLING AGENT - DEMO")
    
    print(f"{Fore.MAGENTA}Demo Scenario: Appointment Confirmation")
    print(f"{Fore.MAGENTA}Language: Simple Hinglish")
    print()
    
    # Initialize agent
    agent = AICallingAgent(
        language_style="simple Hinglish",
        call_purpose="Schedule a follow-up appointment",
        context_json={
            "customer_name": "Rahul Kumar",
            "appointment_date": "2025-12-15",
            "service": "Health checkup",
            "doctor_name": "Dr. Sharma"
        }
    )
    
    # Simulate conversation
    conversation = [
        "Hello?",
        "Haan, boliye",
        "Haan, main available hoon us date pe",
        "Thik hai, confirm kar dijiye please"
    ]
    
    print_header("CALL IN PROGRESS")
    
    for user_message in conversation:
        print_user(user_message)
        
        response = agent.process_message(user_message)
        print_agent(response)
        print()
        
        if agent.is_call_ended():
            break
    
    # Print summary
    print_summary(agent.get_summary_json())
    print()


def run_custom():
    """Run a custom call with user input"""
    
    print_header("AI CALLING AGENT - CUSTOM CALL")
    
    # Get user configuration
    print(f"{Fore.CYAN}Available language styles:")
    print("  1. simple Hinglish")
    print("  2. pure Hindi")
    print("  3. Indian English")
    print("  4. Tamil")
    print("  5. Kannada")
    
    lang_choice = input(f"\n{Fore.WHITE}Select language (1-5) [default: 1]: ").strip() or "1"
    
    lang_map = {
        "1": "simple Hinglish",
        "2": "pure Hindi",
        "3": "Indian English",
        "4": "Tamil",
        "5": "Kannada"
    }
    
    language_style = lang_map.get(lang_choice, "simple Hinglish")
    
    # Get call purpose
    print(f"\n{Fore.CYAN}Common call purposes:")
    print("  1. Schedule appointment")
    print("  2. Payment reminder")
    print("  3. Feedback collection")
    print("  4. Custom purpose")
    
    purpose_choice = input(f"\n{Fore.WHITE}Select purpose (1-4) [default: 1]: ").strip() or "1"
    
    if purpose_choice == "4":
        call_purpose = input(f"{Fore.WHITE}Enter custom call purpose: ").strip()
    else:
        purpose_map = {
            "1": "Schedule a follow-up appointment",
            "2": "Discuss pending payment",
            "3": "Collect feedback on recent service"
        }
        call_purpose = purpose_map.get(purpose_choice, "Schedule a follow-up appointment")
    
    # Get customer name
    customer_name = input(f"\n{Fore.WHITE}Enter customer name [default: User]: ").strip() or "User"
    
    # Build context
    context_json = {"customer_name": customer_name}
    
    if purpose_choice == "1":
        date = input(f"{Fore.WHITE}Enter appointment date (YYYY-MM-DD) [default: 2025-12-15]: ").strip() or "2025-12-15"
        context_json["appointment_date"] = date
        context_json["service"] = "Consultation"
    elif purpose_choice == "2":
        amount = input(f"{Fore.WHITE}Enter pending amount [default: 5000]: ").strip() or "5000"
        context_json["amount"] = amount
        context_json["due_date"] = "2025-12-10"
    
    # Initialize agent
    agent = AICallingAgent(
        language_style=language_style,
        call_purpose=call_purpose,
        context_json=context_json
    )
    
    print_header("CALL STARTED")
    print(f"{Fore.MAGENTA}Type 'quit' or 'exit' to end the call\n")
    
    # Interactive loop
    while not agent.is_call_ended():
        try:
            user_input = input(f"{Fore.YELLOW}You: ").strip()
            
            if user_input.lower() in ['quit', 'exit']:
                user_input = "bye"
            
            if not user_input:
                continue
            
            response = agent.process_message(user_input)
            print_agent(response)
            print()
            
            if user_input.lower() == "bye":
                break
                
        except KeyboardInterrupt:
            print(f"\n\n{Fore.RED}Call interrupted by user.")
            break
        except Exception as e:
            print(f"\n{Fore.RED}Error: {e}")
            break
    
    # Print summary
    print_summary(agent.get_summary_json())
    print()


def main():
    """Main entry point"""
    
    print(f"\n{Fore.CYAN}{Style.BRIGHT}╔═══════════════════════════════════════════════════════════╗")
    print(f"{Fore.CYAN}{Style.BRIGHT}║         AI CALLING AGENT - Multi-Language Support         ║")
    print(f"{Fore.CYAN}{Style.BRIGHT}╚═══════════════════════════════════════════════════════════╝")
    
    print(f"\n{Fore.WHITE}Select mode:")
    print(f"  1. Run demo scenario")
    print(f"  2. Run custom call (interactive)")
    print(f"  3. Exit")
    
    choice = input(f"\n{Fore.WHITE}Enter choice (1-3): ").strip()
    
    if choice == "1":
        run_demo()
    elif choice == "2":
        run_custom()
    elif choice == "3":
        print(f"\n{Fore.GREEN}Goodbye!")
        return
    else:
        print(f"\n{Fore.RED}Invalid choice. Exiting.")
        return
    
    print(f"\n{Fore.GREEN}Thank you for using AI Calling Agent!")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\n{Fore.RED}Error: {e}")
